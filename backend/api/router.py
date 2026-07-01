from fastapi import APIRouter

from backend.api import alerts, auth, packets, predictions, reports, settings, traffic

api_router = APIRouter(prefix="/api/v1")
api_router.include_router(auth.router)
api_router.include_router(packets.router)
api_router.include_router(alerts.router)
api_router.include_router(traffic.router)
api_router.include_router(predictions.router)
api_router.include_router(settings.router)
api_router.include_router(reports.router)
