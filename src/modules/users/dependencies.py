import jwt
from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.ext.asyncio import AsyncSession

from core import db_helper
from modules.users import User
from modules.users.repository import find_user_by_id
from modules.users.utils import decode_jwt

http_bearer = HTTPBearer()
def get_current_payload_token_user(creds : HTTPAuthorizationCredentials = Depends(http_bearer)) -> dict:
    token = creds.credentials

    try:
        payload = decode_jwt(token)
    except jwt.PyJWTError:
        raise HTTPException(status_code=401, detail="Invalid token")
    return payload

async def get_current_user(db: AsyncSession = Depends(db_helper.session_getter), payload: dict= Depends(get_current_payload_token_user)) -> User:
    id_user = payload.get('sub')
    if id_user is None:
        raise HTTPException(status_code=401, detail="Invalid token")
    finded_user = await find_user_by_id(db=db, user_id= int(id_user))
    if finded_user is None:
        raise HTTPException(status_code=401, detail="User not found")
    return finded_user