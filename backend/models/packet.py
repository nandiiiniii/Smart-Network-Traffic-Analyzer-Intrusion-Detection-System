from datetime import datetime

from sqlalchemy import DateTime, Float, Integer, JSON, String
from sqlalchemy.orm import Mapped, mapped_column

from backend.models.base import Base, TimestampMixin


class Packet(Base, TimestampMixin):
    __tablename__ = "packets"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    timestamp: Mapped[datetime] = mapped_column(DateTime, index=True, nullable=False)
    source_ip: Mapped[str] = mapped_column(String(64), index=True, nullable=False)
    destination_ip: Mapped[str] = mapped_column(String(64), index=True, nullable=False)
    source_port: Mapped[int | None] = mapped_column(Integer, nullable=True)
    destination_port: Mapped[int | None] = mapped_column(Integer, nullable=True)
    protocol: Mapped[str] = mapped_column(String(32), index=True, nullable=False)
    ttl: Mapped[int | None] = mapped_column(Integer, nullable=True)
    tcp_flags: Mapped[str | None] = mapped_column(String(32), nullable=True)
    packet_length: Mapped[int] = mapped_column(Integer, nullable=False)
    payload_size: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    interface: Mapped[str | None] = mapped_column(String(128), nullable=True)
    flow_id: Mapped[str | None] = mapped_column(String(255), index=True, nullable=True)
    flow_duration: Mapped[float | None] = mapped_column(Float, nullable=True)
    bytes_per_flow: Mapped[int | None] = mapped_column(Integer, nullable=True)
    packets_per_flow: Mapped[int | None] = mapped_column(Integer, nullable=True)
    window_size: Mapped[int | None] = mapped_column(Integer, nullable=True)
    metadata_json: Mapped[dict | None] = mapped_column(JSON, nullable=True)
