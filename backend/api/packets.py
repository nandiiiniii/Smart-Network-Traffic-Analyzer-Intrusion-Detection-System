from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from backend.auth.dependencies import require_roles
from backend.database.session import get_db_session
from backend.models.user import UserRole
from backend.packet_capture.engine import capture_engine
from backend.schemas.common import MessageResponse, PaginatedResponse
from backend.schemas.packet import CaptureCommand, PacketCreate, PacketRead
from backend.services.packet_service import PacketService

router = APIRouter(prefix="/packets", tags=["Packets"])


@router.get("", response_model=PaginatedResponse[PacketRead])
async def list_packets(
    page: int = 1,
    size: int = 50,
    session: AsyncSession = Depends(get_db_session),
    _=Depends(require_roles(UserRole.admin, UserRole.analyst, UserRole.viewer)),
) -> PaginatedResponse[PacketRead]:
    items, total = await PacketService(session).list_packets(page, size)
    return PaginatedResponse(items=items, total=total, page=page, size=size)


@router.post("", response_model=PacketRead)
async def create_packet(
    data: PacketCreate,
    session: AsyncSession = Depends(get_db_session),
    _=Depends(require_roles(UserRole.admin, UserRole.analyst)),
) -> PacketRead:
    return await PacketService(session).create_packet(data)


@router.post("/capture", response_model=list[PacketRead])
async def capture_packets(
    command: CaptureCommand,
    session: AsyncSession = Depends(get_db_session),
    _=Depends(require_roles(UserRole.admin, UserRole.analyst)),
) -> list[PacketRead]:
    return await PacketService(session).capture(command)


@router.post("/capture/pause", response_model=MessageResponse)
async def pause_capture(
    _=Depends(require_roles(UserRole.admin, UserRole.analyst)),
) -> MessageResponse:    return MessageResponse(message=capture_engine.pause()["status"])


@router.post("/capture/resume", response_model=MessageResponse)
async def pause_capture(
    _=Depends(require_roles(UserRole.admin, UserRole.analyst)),
) -> MessageResponse:    return MessageResponse(message=capture_engine.resume()["status"])


@router.post("/capture/stop", response_model=MessageResponse)
async def pause_capture(
    _=Depends(require_roles(UserRole.admin, UserRole.analyst)),
) -> MessageResponse:    return MessageResponse(message=capture_engine.stop()["status"])
