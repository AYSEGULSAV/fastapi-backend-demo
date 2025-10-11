from passlib.hash import bcrypt

def hash(password: str) -> str:
    # 72 byte limiti nedeniyle şifreyi kısaltıyoruz
    return bcrypt.hash(password[:72])

def verify(password: str, hashed_password: str) -> bool:
    return bcrypt.verify(password[:72], hashed_password)
