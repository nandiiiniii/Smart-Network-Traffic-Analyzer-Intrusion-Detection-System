from datetime import datetime

from pydantic import BaseModel, Field

from backend.schemas.common import ORMModel


class PacketCreate(BaseModel):
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    source_ip: str
    destination_ip: str
    source_port: int | None = None
    destination_port: int | None = None
    protocol: str
    ttl: int | None = None
    tcp_flags: str | None = None
    packet_length: int = Field(ge=0)
    payload_size: int = Field(default=0, ge=0)
    interface: str | None = None
    window_size: int | None = None
    metadata_json: dict | None = None


class PacketRead(PacketCreate, ORMModel):
    id: int
    flow_id: str | None = None
    flow_duration: float | None = None
    bytes_per_flow: int | None = None
    packets_per_flow: int | None = None
    created_at: datetime


class CaptureCommand(BaseModel):
    interface: str | None = None
    limit: int = Field(default=100, ge=1, le=10000)
    simulate: bool = True
