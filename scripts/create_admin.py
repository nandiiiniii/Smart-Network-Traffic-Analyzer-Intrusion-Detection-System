import asyncio

from backend.database.session import AsyncSessionLocal, create_database_schema
from backend.models.user import UserRole
from backend.schemas.auth import UserCreate
from backend.services.auth_service import AuthService


async def main() -> None:
    await create_database_schema()
    async with AsyncSessionLocal() as session:
        service = AuthService(session)
        user = await service.register(
            UserCreate(
                email="admin@example.com",
                full_name="SNTA Admin",
                password="ChangeMe123!",
                role=UserRole.admin,
            )
        )
        print(f"Created admin user: {user.email}")


if __name__ == "__main__":
    asyncio.run(main())
