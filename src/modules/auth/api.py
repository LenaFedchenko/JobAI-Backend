# 10. Сделай api.py
# Это уже сами роуты.
# Сначала достаточно 3 роутов:
# POST /auth/register
# POST /auth/login
# GET /auth/me
# Что они делают:
# /register — создаёт пользователя
# /login — возвращает JWT-токен
# /me — возвращает текущего пользователя по токену
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from src.core import db_helper
from src.modules.auth import RegisterSchema, LoginSchema, UserReadSchema, User, TokenSchema
from src.modules.auth.dependencies import get_current_user
from src.modules.auth.use_cases import registration, authorization

router = APIRouter(
    prefix="/auth",
    tags=["Auth"]
)

@router.post("/register", response_model=UserReadSchema)
async def register_user_handler(user: RegisterSchema, db: AsyncSession = Depends(db_helper.session_getter)):
    created_user = await registration(
        user= user,
        db= db
    )
    return created_user

@router.post("/login", response_model=TokenSchema)
async def login_handler(user: LoginSchema, db: AsyncSession = Depends(db_helper.session_getter)):
    auth_user = await authorization(
        user_login= user,
        db= db
    )
    return auth_user

@router.get("/me", response_model= UserReadSchema)
async def me_handler(
    current_user: User = Depends(get_current_user)
):
    return current_user