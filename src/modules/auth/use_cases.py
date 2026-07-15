from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from src.core import settings
from .utils.jwt_tool import encode_jwt
from src.modules.auth import RegisterSchema, LoginSchema
from src.modules.auth.repository import find_user_by_email, create_user
from src.modules.auth.utils.password import hash_password, validate_password


async def registration(user: RegisterSchema, db: AsyncSession):
    if user.password != user.confirm_password:
        raise HTTPException(status_code=400, detail="Bad request")
    if await find_user_by_email(db= db,email=user.email):
        raise HTTPException(status_code=400, detail="Email already registered")
    hashed_password = hash_password(password= user.password)
    user_created = await create_user(
        db=db,
        email=user.email,
        username=user.username,
        hashed_password= hashed_password,
    )
    return user_created


async def authorization(user_login: LoginSchema, db: AsyncSession):
    user_by_email = await find_user_by_email(db= db,email=user_login.email)
    if not user_by_email:
        raise HTTPException(status_code=401, detail="Unauthorized")
    conf_passw = validate_password(user_login.password, user_by_email.hashed_password)
    if not conf_passw:
        raise HTTPException(status_code=401, detail="Bad request")
    jwt_enc = encode_jwt(
        payload={
            "sub": str(user_by_email.id),
            "email": user_login.email,
            "username": user_by_email.username
        },
    )
    return {
        "access_token": jwt_enc,
        "token_type": "bearer",
        "expires_in": settings.jwt.access_token_expires_minutes,
    }

