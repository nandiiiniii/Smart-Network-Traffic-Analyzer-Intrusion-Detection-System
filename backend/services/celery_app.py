from celery import Celery

from backend.config.settings import get_settings

settings = get_settings()

celery_app = Celery(
    "snta_ids",
    broker=settings.redis_url.replace("/0", "/1"),
    backend=settings.redis_url.replace("/0", "/2"),
)
celery_app.conf.task_routes = {"backend.services.tasks.*": {"queue": "snta"}}
