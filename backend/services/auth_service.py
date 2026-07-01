from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from backend.auth.security import (
    create_access_token,
    create_refresh_token,
    hash_password,
    hash_token,
    verify_password,
)
from backend.models.user import User
from backend.repositories.user_repository import UserRepository
from backend.schemas.auth import TokenResponse, UserCreate, UserLogin


class AuthService:
    def __init__(self, session: AsyncSession) -> None:
        self.users = UserRepository(session)

    async def register(self, data: UserCreate) -> User:
        existing = await self.users.get_by_email(data.email)
        if existing:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Email already registered")
        return await self.users.create(
            {
                "email": data.email.lower(),
                "full_name": data.full_name,
                "hashed_password": hash_password(data.password),
                "role": data.role,
            }
        )

    async def login(self, data: UserLogin) -> TokenResponse:
        user = await self.users.get_by_email(data.email)
        if user is None or not verify_password(data.password, user.hashed_password):
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid email or password")
        if not user.is_active:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="User is inactive")
        refresh_token = create_refresh_token(str(user.id))
        await self.users.update(user, {"refresh_token_hash": hash_token(refresh_token)})
        return TokenResponse(
            access_token=create_access_token(str(user.id), user.role.value),
            refresh_token=refresh_token,
        )

    async def logout(self, user: User) -> None:
        await self.users.update(user, {"refresh_token_hash": ""})

    async def refresh(self, token: str) -> TokenResponse:
        from backend.auth.security import decode_token

        try:
            payload = decode_token(token, expected_type="refresh")
            user = await self.users.get(int(payload["sub"]))
        except (ValueError, KeyError, TypeError):
            user = None
        if user is None or user.refresh_token_hash != hash_token(token):
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid refresh token")
        refresh_token = create_refresh_token(str(user.id))
        await self.users.update(user, {"refresh_token_hash": hash_token(refresh_token)})
        return TokenResponse(
            access_token=create_access_token(str(user.id), user.role.value),
            refresh_token=refresh_token,
        )
