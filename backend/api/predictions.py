from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from backend.auth.dependencies import require_roles
from backend.database.session import get_db_session
from backend.ml_engine.service import MLDetectionService
from backend.models.user import UserRole
from backend.schemas.prediction import PredictionRead, PredictionRequest, TrainingResult

router = APIRouter(prefix="/predictions", tags=["ML IDS"])


@router.post("", response_model=PredictionRead)
async def predict(
    request: PredictionRequest,
    session: AsyncSession = Depends(get_db_session),
    _=Depends(require_roles(UserRole.admin, UserRole.analyst)),
) -> PredictionRead:
    return await MLDetectionService(session).predict(request)


@router.post("/train", response_model=TrainingResult)
async def train(
    dataset_path: str,
    target_column: str = "Label",
    session: AsyncSession = Depends(get_db_session),
    _=Depends(require_roles(UserRole.admin)),
) -> TrainingResult:
    return MLDetectionService(session).train_from_csv(dataset_path, target_column)
