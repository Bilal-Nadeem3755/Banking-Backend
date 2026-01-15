from passlib.context import CryptContext

pwd_context = CryptContext(
    schemes=["argon2"],
    deprecated="auto"
)

def hash_password(password: str) -> str:
    """
    Argon2 password hash
    No 72 bytes limit
    """
    return pwd_context.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Login ke time password verify
    """
    return pwd_context.verify(plain_password, hashed_password)
