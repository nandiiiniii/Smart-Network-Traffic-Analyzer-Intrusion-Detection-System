from datetime import datetime

from pydantic import BaseModel

from backend.schemas.common import ORMModel


class TrafficStatisticRead(ORMModel):
    id: int
    window_start: datetime
    window_end: datetime
    packets_per_second: float
    bandwidth_bps: float
    average_packet_size: float
    active_connections: int
    top_sources: list
    top_destinations: list
    top_protocols: list
    top_ports: list
    timeline: list


class TrafficSummary(BaseModel):
    packets_per_second: float
    bandwidth_bps: float
    average_packet_size: float
    active_connections: int
    top_sources: list[dict]
    top_destinations: list[dict]
    top_protocols: list[dict]
    top_ports: list[dict]
    timeline: list[dict]
