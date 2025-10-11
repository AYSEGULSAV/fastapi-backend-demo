import hashlib
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash(password: str) -> str:
    # Parolayı SHA256 ile 32 byte özetle
    sha_pw = hashlib.sha256(password.encode('utf-8')).digest()
    return pwd_context.hash(sha_pw)

def verify(password: str, hashed_password: str) -> bool:
    sha_pw = hashlib.sha256(password.encode('utf-8')).digest()
    return pwd_context.verify(sha_pw, hashed_password)
