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
    id: int
    email: EmailStr
    username: str

class TokenSchema(BaseModel):
    access_token: str
    token_type: str = "bearer"
    expires_in: int
