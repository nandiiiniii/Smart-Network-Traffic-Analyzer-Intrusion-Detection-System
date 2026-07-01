from sqlalchemy.ext.asyncio import AsyncSession

from backend.database.session import get_db_session

SessionDependency = AsyncSession

__all__ = ["get_db_session", "SessionDependency"]
