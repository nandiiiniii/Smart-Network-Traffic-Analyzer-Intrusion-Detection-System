from typing import Any, Generic, TypeVar

from sqlalchemy import Select, func, select
from sqlalchemy.ext.asyncio import AsyncSession

ModelT = TypeVar("ModelT")


class AsyncRepository(Generic[ModelT]):
    def __init__(self, session: AsyncSession, model: type[ModelT]) -> None:
        self.session = session
        self.model = model

    async def get(self, object_id: int) -> ModelT | None:
        return await self.session.get(self.model, object_id)

    async def list(self, page: int = 1, size: int = 50, statement: Select | None = None) -> list[ModelT]:
        query = statement or select(self.model)
        result = await self.session.execute(query.offset((page - 1) * size).limit(size))
        return list(result.scalars().all())

    async def count(self, statement: Select | None = None) -> int:
        if statement is None:
            query = select(func.count()).select_from(self.model)
        else:
            query = select(func.count()).select_from(statement.subquery())
        result = await self.session.execute(query)
        return int(result.scalar_one())

    async def create(self, data: dict[str, Any]) -> ModelT:
        instance = self.model(**data)
        self.session.add(instance)
        await self.session.commit()
        await self.session.refresh(instance)
        return instance

    async def update(self, instance: ModelT, data: dict[str, Any]) -> ModelT:
        for key, value in data.items():
            if value is not None:
                setattr(instance, key, value)
        await self.session.commit()
        await self.session.refresh(instance)
        return instance

    async def delete(self, instance: ModelT) -> None:
        await self.session.delete(instance)
        await self.session.commit()
