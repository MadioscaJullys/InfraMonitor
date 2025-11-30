# core/security.py

from datetime import datetime, timedelta, timezone
from jose import JWTError, jwt
from passlib.context import CryptContext
from core.config import settings

# Troca o esquema para Argon2 (sem limite de bytes)
pwd_context = CryptContext(schemes=["argon2"], deprecated="auto")

def hash_password(password: str) -> str:
    """
    Gera o hash da senha usando Argon2 (sem limite de tamanho).
    """
    if isinstance(password, bytes):
        password = password.decode("utf-8")

    password = password.strip()
    return pwd_context.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Verifica a senha com Argon2.
    """
    if isinstance(plain_password, bytes):
        plain_password = plain_password.decode("utf-8")

    plain_password = plain_password.strip()
    return pwd_context.verify(plain_password, hashed_password)

def create_access_token(data: dict, expires_delta: timedelta | None = None):
    """
    Gera um token JWT com expiração configurável.
    """
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + (expires_delta or timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES))
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)


def needs_rehash(hashed_password: str) -> bool:
    """Return True if the stored hash should be re-hashed with current policy.

    Uses passlib's needs_update to detect outdated hashes (e.g., different
    scheme or parameters). Returns False on error.
    """
    try:
        return pwd_context.needs_update(hashed_password)
    except Exception:
        return False
