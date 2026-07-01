from datetime import datetime

from pydantic import BaseModel

from backend.models.alert import AlertSeverity, AlertStatus
from backend.schemas.common import ORMModel


class AlertCreate(BaseModel):
    title: str
    description: str
    severity: AlertSeverity
    status: AlertStatus = AlertStatus.open
    source: str = "rule"
    rule_name: str | None = None
    source_ip: str | None = None
    destination_ip: str | None = None


class AlertUpdate(BaseModel):
    status: AlertStatus | None = None
    is_read: bool | None = None


class AlertRead(AlertCreate, ORMModel):
    id: int
    is_read: bool
    acknowledged_by: int | None = None
    created_at: datetime
