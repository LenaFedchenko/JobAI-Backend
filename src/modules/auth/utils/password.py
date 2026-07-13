import bcrypt


def hash_password(password: str) -> str:
    salt = bcrypt.gensalt()
    passw_bytes = password.encode("utf-8")
    hashed_password = bcrypt.hashpw(passw_bytes, salt)
    return hashed_password.decode("utf-8")


def validate_password(password: str, hashed_password: str) -> bool:
    return bcrypt.checkpw(
        password.encode("utf-8"),
        hashed_password.encode("utf-8"),
    )