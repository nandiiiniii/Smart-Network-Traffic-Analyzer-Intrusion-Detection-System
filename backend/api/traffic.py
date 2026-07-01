from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from backend.auth.dependencies import require_roles
from backend.database.session import get_db_session
from backend.models.user import UserRole
from backend.schemas.statistic import TrafficSummary
from backend.services.traffic_service import TrafficService

router = APIRouter(prefix="/traffic", tags=["Traffic Analysis"])


@router.get("/summary", response_model=TrafficSummary)
async def summary(
    minutes: int = 5,
    session: AsyncSession = Depends(get_db_session),
    _=Depends(require_roles(UserRole.admin, UserRole.analyst, UserRole.viewer)),
) -> TrafficSummary:
    return await TrafficService(session).summarize(minutes)
