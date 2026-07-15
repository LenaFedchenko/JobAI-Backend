import jwt
from datetime import datetime, timedelta, timezone

from src.core.config import settings

def encode_jwt(
    payload: dict,
    expire_time_delta: timedelta | None = None,
):
    private_key = settings.jwt.private_key_path.read_text()
    algorithm = settings.jwt.algorithm

    to_encode = payload.copy()
    now = datetime.now(timezone.utc)

    if expire_time_delta:
        expire_time = now + expire_time_delta
    else:
        expire_time = now + timedelta(
            minutes=settings.jwt.access_token_expires_minutes
        )
    to_encode.update(
        exp=expire_time,
        iat=now,
    )
    return jwt.encode(
        to_encode,
        private_key,
        algorithm=algorithm,
    )


def decode_jwt(token: str | bytes):
    public_key = settings.jwt.public_key_path.read_text()

    return jwt.decode(
        token,
        public_key,
        algorithms=[settings.jwt.algorithm],
    )

