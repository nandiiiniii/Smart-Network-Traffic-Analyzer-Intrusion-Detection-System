from fastapi import APIRouter, Depends, HTTPException, Response
from sqlalchemy.ext.asyncio import AsyncSession

from backend.auth.dependencies import get_current_user, require_roles
from backend.database.session import get_db_session
from backend.models.alert import AlertSeverity, AlertStatus
from backend.models.user import User, UserRole
from backend.schemas.alert import AlertCreate, AlertRead, AlertUpdate
from backend.schemas.common import PaginatedResponse
from backend.services.alert_service import AlertService

router = APIRouter(prefix="/alerts", tags=["Alerts"])


@router.get("", response_model=PaginatedResponse[AlertRead])
async def list_alerts(
    page: int = 1,
    size: int = 50,
    search: str | None = None,
    severity: AlertSeverity | None = None,
    status: AlertStatus | None = None,
    unread: bool | None = None,
    session: AsyncSession = Depends(get_db_session),
    _=Depends(require_roles(UserRole.admin, UserRole.analyst, UserRole.viewer)),
) -> PaginatedResponse[AlertRead]:
    items, total = await AlertService(session).list(page, size, search, severity, status, unread)
    return PaginatedResponse(items=items, total=total, page=page, size=size)


@router.post("", response_model=AlertRead)
async def create_alert(
    data: AlertCreate,
    session: AsyncSession = Depends(get_db_session),
    _=Depends(require_roles(UserRole.admin, UserRole.analyst)),
) -> AlertRead:
    return await AlertService(session).create(data)


@router.post("/analyze", response_model=list[AlertRead])
async def analyze_alerts(
    minutes: int = 5,
    session: AsyncSession = Depends(get_db_session),
    _=Depends(require_roles(UserRole.admin, UserRole.analyst)),
) -> list[AlertRead]:
    return await AlertService(session).analyze_recent_packets(minutes)


@router.patch("/{alert_id}", response_model=AlertRead)
async def update_alert(
    alert_id: int,
    data: AlertUpdate,
    user: User = Depends(get_current_user),
    session: AsyncSession = Depends(get_db_session),
) -> AlertRead:
    alert = await AlertService(session).update(alert_id, data, user.id)
    if alert is None:
        raise HTTPException(status_code=404, detail="Alert not found")
    return alert


@router.get("/export.csv")
async def export_alerts(
    session: AsyncSession = Depends(get_db_session),
    _=Depends(require_roles(UserRole.admin, UserRole.analyst)),
) -> Response:
    csv_data = await AlertService(session).export_csv()
    return Response(
        content=csv_data,
        media_type="text/csv",
        headers={"Content-Disposition": "attachment; filename=alerts.csv"},
    )
