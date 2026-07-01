from datetime import datetime, timedelta

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.models.packet import Packet
from backend.repositories.base import AsyncRepository


class PacketRepository(AsyncRepository[Packet]):
    def __init__(self, session: AsyncSession) -> None:
        super().__init__(session, Packet)

    async def recent(self, minutes: int = 5, limit: int = 1000) -> list[Packet]:
        since = datetime.utcnow() - timedelta(minutes=minutes)
        result = await self.session.execute(
            select(Packet).where(Packet.timestamp >= since).order_by(Packet.timestamp.desc()).limit(limit)
        )
        return list(result.scalars().all())
