from passlib.context import CryptContext
from jose import jwt
from datetime import datetime, timedelta

SECRET_KEY = "SECRET"
ALGORITHM = "HS256"
pwd = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)
def hash_password(password: str) -> str:
    # bcrypt limit = 72 bytes
    if isinstance(password, str):
        password = password.encode("utf-8")
    return pwd.hash(password[:72])
def verify_password(p, h): return pwd.verify(p, h)

def create_access_token(data):
    data["exp"] = datetime.utcnow() + timedelta(minutes=15)
    return jwt.encode(data, SECRET_KEY, algorithm=ALGORITHM)

def create_refresh_token(data):
    data["exp"] = datetime.utcnow() + timedelta(days=7)
    return jwt.encode(data, SECRET_KEY, algorithm=ALGORITHM)
