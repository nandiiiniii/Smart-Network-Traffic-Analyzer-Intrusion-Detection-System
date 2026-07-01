from backend.services.celery_app import celery_app


@celery_app.task(name="backend.services.tasks.health_ping")
def health_ping() -> str:
    return "ok"
