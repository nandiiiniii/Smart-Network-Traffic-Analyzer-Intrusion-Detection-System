from collections import Counter
from datetime import datetime, timedelta
import json

from redis.asyncio import Redis
from sqlalchemy.ext.asyncio import AsyncSession

from backend.config.settings import get_settings
from backend.models.statistic import TrafficStatistic
from backend.repositories.generic import StatisticRepository
from backend.repositories.packet_repository import PacketRepository
from backend.schemas.statistic import TrafficSummary
from backend.websocket.manager import websocket_manager

settings = get_settings()


class TrafficService:
    def __init__(self, session: AsyncSession) -> None:
        self.packets = PacketRepository(session)
        self.statistics = StatisticRepository(session)

    async def summarize(self, minutes: int = 5) -> TrafficSummary:
        cache_key = f"traffic-summary:{minutes}"
        redis = Redis.from_url(settings.redis_url, decode_responses=True)
        try:
            cached = await redis.get(cache_key)
            if cached:
                return TrafficSummary.model_validate(json.loads(cached))
        except Exception:
            cached = None
        packets = await self.packets.recent(minutes=minutes)
        duration = max(minutes * 60, 1)
        total_bytes = sum(packet.packet_length for packet in packets)
        connections = {packet.flow_id for packet in packets if packet.flow_id}

        def top(counter: Counter, limit: int = 5) -> list[dict]:
            return [{"name": key, "value": value} for key, value in counter.most_common(limit)]

        protocol_counter = Counter(packet.protocol for packet in packets)
        source_counter = Counter(packet.source_ip for packet in packets)
        destination_counter = Counter(packet.destination_ip for packet in packets)
        port_counter = Counter(str(packet.destination_port) for packet in packets if packet.destination_port)
        timeline_counter = Counter(packet.timestamp.replace(second=0, microsecond=0).isoformat() for packet in packets)
        timeline = [{"time": key, "packets": value} for key, value in sorted(timeline_counter.items())]
        average_size = total_bytes / len(packets) if packets else 0.0
        summary = TrafficSummary(
            packets_per_second=len(packets) / duration,
            bandwidth_bps=(total_bytes * 8) / duration,
            average_packet_size=average_size,
            active_connections=len(connections),
            top_sources=top(source_counter),
            top_destinations=top(destination_counter),
            top_protocols=top(protocol_counter),
            top_ports=top(port_counter),
            timeline=timeline,
        )
        await websocket_manager.broadcast("traffic", summary.model_dump(mode="json"))
        try:
            await redis.setex(cache_key, 10, summary.model_dump_json())
        except Exception:
            pass
        return summary

    async def persist_summary(self, minutes: int = 5) -> TrafficStatistic:
        summary = await self.summarize(minutes)
        now = datetime.utcnow()
        return await self.statistics.create(
            {
                "window_start": now - timedelta(minutes=minutes),
                "window_end": now,
                **summary.model_dump(),
            }
        )
