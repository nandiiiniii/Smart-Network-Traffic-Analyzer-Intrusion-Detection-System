from sqlalchemy import Select, or_, select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.models.alert import Alert, AlertSeverity, AlertStatus
from backend.repositories.base import AsyncRepository


class AlertRepository(AsyncRepository[Alert]):
    def __init__(self, session: AsyncSession) -> None:
        super().__init__(session, Alert)

    def filtered_statement(
        self,
        search: str | None = None,
        severity: AlertSeverity | None = None,
        status: AlertStatus | None = None,
        unread: bool | None = None,
    ) -> Select:
        query = select(Alert).order_by(Alert.created_at.desc())
        if search:
            pattern = f"%{search}%"
            query = query.where(or_(Alert.title.ilike(pattern), Alert.description.ilike(pattern)))
        if severity:
            query = query.where(Alert.severity == severity)
        if status:
            query = query.where(Alert.status == status)
        if unread is not None:
            query = query.where(Alert.is_read.is_(unread))
        return query
