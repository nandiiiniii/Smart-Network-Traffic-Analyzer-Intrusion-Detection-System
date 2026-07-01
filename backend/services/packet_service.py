from sqlalchemy.ext.asyncio import AsyncSession

from backend.packet_capture.engine import PacketCaptureEngine
from backend.packet_processing.processor import PacketProcessor
from backend.repositories.packet_repository import PacketRepository
from backend.schemas.packet import CaptureCommand, PacketCreate, PacketRead
from backend.websocket.manager import websocket_manager


capture_engine = PacketCaptureEngine()
packet_processor = PacketProcessor()


class PacketService:
    def __init__(self, session: AsyncSession) -> None:
        self.repository = PacketRepository(session)

    async def create_packet(self, data: PacketCreate) -> PacketRead:
        packet = await self.repository.create(packet_processor.enrich(data))
        packet_read = PacketRead.model_validate(packet)
        await websocket_manager.broadcast("packet", packet_read.model_dump(mode="json"))
        return packet_read

    async def list_packets(self, page: int = 1, size: int = 50) -> tuple[list[PacketRead], int]:
        packets = await self.repository.list(page=page, size=size)
        total = await self.repository.count()
        return [PacketRead.model_validate(packet) for packet in packets], total

    async def capture(self, command: CaptureCommand) -> list[PacketRead]:
        capture_engine.start(command.interface)
        packets = capture_engine.simulated_packets(command.limit, command.interface)
        created: list[PacketRead] = []
        for packet in packets:
            created.append(await self.create_packet(packet))
        return created
