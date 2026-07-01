from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from backend.auth.dependencies import require_roles
from backend.database.session import get_db_session
from backend.models.user import UserRole
from backend.schemas.settings import InterfaceRead, SettingRead, SettingUpdate
from backend.services.settings_service import SettingsService

router = APIRouter(prefix="/settings", tags=["Settings"])


@router.get("/interfaces", response_model=list[InterfaceRead])
async def interfaces(
    session: AsyncSession = Depends(get_db_session),
    _=Depends(require_roles(UserRole.admin, UserRole.analyst, UserRole.viewer)),
) -> list[InterfaceRead]:
    return SettingsService(session).interfaces()


@router.get("", response_model=list[SettingRead])
async def list_settings(
    session: AsyncSession = Depends(get_db_session),
    _=Depends(require_roles(UserRole.admin, UserRole.analyst)),
) -> list[SettingRead]:
    return await SettingsService(session).list()


@router.put("/{key}", response_model=SettingRead)
async def update_setting(
    key: str,
    data: SettingUpdate,
    session: AsyncSession = Depends(get_db_session),
    _=Depends(require_roles(UserRole.admin)),
) -> SettingRead:
    return await SettingsService(session).upsert(key, data)


@router.get("/backup")
async def backup_settings(
    session: AsyncSession = Depends(get_db_session),
    _=Depends(require_roles(UserRole.admin)),
) -> dict:
    return await SettingsService(session).backup()


@router.post("/restore", response_model=list[SettingRead])
async def restore_settings(
    payload: dict,
    session: AsyncSession = Depends(get_db_session),
    _=Depends(require_roles(UserRole.admin)),
) -> list[SettingRead]:
    return await SettingsService(session).restore(payload)
