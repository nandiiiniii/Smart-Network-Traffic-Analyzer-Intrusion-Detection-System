from enum import Enum

from sqlalchemy import Boolean, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.models.base import Base, TimestampMixin
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from backend.models.user import User

# ... existing code ...
    acknowledged_by_user: Mapped["User"] = relationship(back_populates="alerts")

class AlertSeverity(str, Enum):
    low = "low"
    medium = "medium"
    high = "high"
    critical = "critical"


class AlertStatus(str, Enum):
    open = "open"
    investigating = "investigating"
    resolved = "resolved"


class Alert(Base, TimestampMixin):
    __tablename__ = "alerts"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    title: Mapped[str] = mapped_column(String(255), nullable=False)
    description: Mapped[str] = mapped_column(Text, nullable=False)
    severity: Mapped[AlertSeverity] = mapped_column(default=AlertSeverity.low, nullable=False)
    status: Mapped[AlertStatus] = mapped_column(default=AlertStatus.open, nullable=False)
    source: Mapped[str] = mapped_column(String(64), default="rule", nullable=False)
    rule_name: Mapped[str | None] = mapped_column(String(128), nullable=True)
    source_ip: Mapped[str | None] = mapped_column(String(64), index=True, nullable=True)
    destination_ip: Mapped[str | None] = mapped_column(String(64), index=True, nullable=True)
    is_read: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    acknowledged_by: Mapped[int | None] = mapped_column(ForeignKey("users.id"), nullable=True)

    acknowledged_by_user: Mapped["User"] = relationship(back_populates="alerts")
