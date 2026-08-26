from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from loguru import logger

from backend.api.router import api_router
from backend.api.websocket import router as websocket_router
from backend.config.settings import get_settings
from backend.database.session import create_database_schema
from backend.middleware.errors import install_exception_handlers
from backend.middleware.security import RateLimitMiddleware, SecurityHeadersMiddleware
from backend.services.scheduler import start_scheduler

settings = get_settings()


def create_app() -> FastAPI:
    app = FastAPI(
        title=f"{settings.project_name} API",
        version="0.1.0",
description=(
            "Enterprise Smart Network Traffic Analyzer and AI-Based Intrusion "
            "Detection System"
        ),    )
    logger.remove()
    logger.add(lambda message: print(message, end=""), level=settings.log_level)

    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    app.add_middleware(SecurityHeadersMiddleware)
    app.add_middleware(RateLimitMiddleware)
    install_exception_handlers(app)

    app.include_router(api_router)
    app.include_router(websocket_router)

    @app.get("/health", tags=["Operations"])
    async def health_check() -> dict[str, str]:
        return {"status": "ok", "service": "snta-ids-backend", "environment": settings.environment}

    @app.on_event("startup")
    async def startup() -> None:
        await create_database_schema()
        start_scheduler()

    return app


app = create_app()
