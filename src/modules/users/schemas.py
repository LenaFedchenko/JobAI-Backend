# 7. Сделай schemas.py
# В этом файле будут Pydantic-схемы.
# Для старта нужны:
# схема регистрации
# схема логина
# схема ответа пользователя
# схема токена
# Разделяй данные так:
# UserRegister — что приходит при регистрации
# UserLogin — что приходит при логине
# UserRead — что отдаёшь наружу
# Token — что отдаёшь после авторизации
# Важно: наружу нельзя отдавать hashed_password.
from pydantic import BaseModel, EmailStr, ConfigDict


class RegisterSchema(BaseModel):
    username: str
    email: EmailStr
    password: str
    confirm_password: str

class LoginSchema(BaseModel):
    email: EmailStr
    password: str

class UserReadSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    full_name: str
    email: EmailStr

class TokenSchema(BaseModel):
    access_token: str
    token_type: str = "bearer"
    expires_in: int
