from datetime import datetime

from pydantic import BaseModel, Field

from backend.schemas.common import ORMModel


class PredictionRequest(BaseModel):
    packet_id: int | None = None
    features: dict[str, float] = Field(default_factory=dict)


class PredictionCreate(BaseModel):
    packet_id: int | None = None
    model_name: str
    model_version: str
    label: str
    confidence: float = Field(ge=0, le=1)
    features: dict


class PredictionRead(PredictionCreate, ORMModel):
    id: int
    created_at: datetime


class TrainingResult(BaseModel):
    model_name: str
    model_version: str
    metrics: dict[str, float | list]
    saved_path: str
