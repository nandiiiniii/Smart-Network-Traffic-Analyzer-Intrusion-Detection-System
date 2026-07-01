from pydantic import BaseModel

from backend.schemas.common import ORMModel


class InterfaceRead(ORMModel):
    id: int | None = None
    name: str
    display_name: str
    mac_address: str | None = None
    ip_address: str | None = None
    is_active: bool = False
    is_selected: bool = False


class SettingRead(ORMModel):
    id: int
    key: str
    value: dict
    description: str | None = None


class SettingUpdate(BaseModel):
    value: dict
    description: str | None = None
