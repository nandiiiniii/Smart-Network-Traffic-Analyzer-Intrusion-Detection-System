from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.models.setting import SystemSetting
from backend.packet_capture.engine import capture_engine
from backend.repositories.generic import SettingRepository
from backend.schemas.settings import InterfaceRead, SettingRead, SettingUpdate


class SettingsService:
    def __init__(self, session: AsyncSession) -> None:
        self.repository = SettingRepository(session)

    def interfaces(self) -> list[InterfaceRead]:
        return capture_engine.list_interfaces()

    async def upsert(self, key: str, data: SettingUpdate) -> SettingRead:
        result = await self.repository.session.execute(select(SystemSetting).where(SystemSetting.key == key))
        setting = result.scalar_one_or_none()
        payload = {"key": key, "value": data.value, "description": data.description}
        if setting is None:
            setting = await self.repository.create(payload)
        else:
            setting = await self.repository.update(setting, payload)
        return SettingRead.model_validate(setting)

    async def list(self) -> list[SettingRead]:
        rows = await self.repository.list(page=1, size=1000)
        return [SettingRead.model_validate(row) for row in rows]

    async def backup(self) -> dict:
        return {"settings": [setting.model_dump() for setting in await self.list()]}

    async def restore(self, payload: dict) -> list[SettingRead]:
        restored: list[SettingRead] = []
        for item in payload.get("settings", []):
            restored.append(
                await self.upsert(
                    item["key"],
                    SettingUpdate(value=item.get("value", {}), description=item.get("description")),
                )
            )
        return restored
