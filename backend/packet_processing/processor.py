from collections import defaultdict
from datetime import datetime

from backend.schemas.packet import PacketCreate


class PacketProcessor:
    def __init__(self) -> None:
        self.flow_first_seen: dict[str, datetime] = {}
        self.flow_bytes: defaultdict[str, int] = defaultdict(int)
        self.flow_packets: defaultdict[str, int] = defaultdict(int)

    def enrich(self, packet: PacketCreate) -> dict:
        flow_id = self.build_flow_id(packet)
        first_seen = self.flow_first_seen.setdefault(flow_id, packet.timestamp)
        self.flow_bytes[flow_id] += packet.packet_length
        self.flow_packets[flow_id] += 1
        payload = packet.model_dump()
        payload.update(
            {
                "protocol": packet.protocol.upper(),
                "flow_id": flow_id,
                "flow_duration": max((packet.timestamp - first_seen).total_seconds(), 0.0),
                "bytes_per_flow": self.flow_bytes[flow_id],
                "packets_per_flow": self.flow_packets[flow_id],
            }
        )
        return payload

    @staticmethod
    def build_flow_id(packet: PacketCreate) -> str:
        endpoints = sorted([packet.source_ip, packet.destination_ip])
        ports = sorted([str(packet.source_port or 0), str(packet.destination_port or 0)])
        return f"{packet.protocol.upper()}:{endpoints[0]}:{ports[0]}:{endpoints[1]}:{ports[1]}"
