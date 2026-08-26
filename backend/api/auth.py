from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from backend.auth.dependencies import get_current_user, require_roles
from backend.database.session import get_db_session
from backend.models.user import User, UserRole
from backend.schemas.auth import TokenRefreshRequest, TokenResponse, UserCreate, UserLogin, UserRead
from backend.schemas.common import MessageResponse
from backend.services.auth_service import AuthService

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/register", response_model=UserRead, status_code=status.HTTP_201_CREATED)
async def register(data: UserCreate, session: AsyncSession = Depends(get_db_session)) -> User:
    return await AuthService(session).register(data)


@router.post("/login", response_model=TokenResponse)
async def login(data: UserLogin, session: AsyncSession = Depends(get_db_session)) -> TokenResponse:
    return await AuthService(session).login(data)


@router.post("/refresh", response_model=TokenResponse)
async def refresh(
    data: TokenRefreshRequest,
    session: AsyncSession = Depends(get_db_session),
) -> TokenResponse:    return await AuthService(session).refresh(data.refresh_token)


@router.post("/logout", response_model=MessageResponse)
async def logout(
    user: User = Depends(get_current_user),
    session: AsyncSession = Depends(get_db_session),
) -> MessageResponse:
    await AuthService(session).logout(user)
    return MessageResponse(message="Logged out")


@router.get("/me", response_model=UserRead)
async def me(user: User = Depends(get_current_user)) -> User:
    return user


@router.get("/admin-only", response_model=MessageResponse)
async def admin_only(user: User = Depends(require_roles(UserRole.admin))) -> MessageResponse:
    return MessageResponse(message=f"Welcome admin {user.email}")
