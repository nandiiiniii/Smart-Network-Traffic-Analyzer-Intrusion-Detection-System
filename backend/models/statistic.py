from datetime import datetime

from sqlalchemy import DateTime, Float, Integer, JSON
from sqlalchemy.orm import Mapped, mapped_column

from backend.models.base import Base, TimestampMixin


class TrafficStatistic(Base, TimestampMixin):
    __tablename__ = "traffic_statistics"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    window_start: Mapped[datetime] = mapped_column(DateTime, index=True, nullable=False)
    window_end: Mapped[datetime] = mapped_column(DateTime, index=True, nullable=False)
    packets_per_second: Mapped[float] = mapped_column(Float, nullable=False)
    bandwidth_bps: Mapped[float] = mapped_column(Float, nullable=False)
    average_packet_size: Mapped[float] = mapped_column(Float, nullable=False)
    active_connections: Mapped[int] = mapped_column(Integer, nullable=False)
    top_sources: Mapped[list] = mapped_column(JSON, default=list, nullable=False)
    top_destinations: Mapped[list] = mapped_column(JSON, default=list, nullable=False)
    top_protocols: Mapped[list] = mapped_column(JSON, default=list, nullable=False)
    top_ports: Mapped[list] = mapped_column(JSON, default=list, nullable=False)
    timeline: Mapped[list] = mapped_column(JSON, default=list, nullable=False)
