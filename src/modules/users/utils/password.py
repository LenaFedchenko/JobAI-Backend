import bcrypt


def hash_password(password: str) -> str:
    salt = bcrypt.gensalt()
    passw_bytes: bytes = password.encode()
    return bcrypt.hashpw(passw_bytes, salt)

def validate_password(password: str, hashed_password: str):
    return bcrypt.checkpw(password.encode(), hashed_password)

