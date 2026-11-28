from datetime import datetime, timedelta
from jose import jwt
from passlib.context import CryptContext

PWD_CONTEXT = CryptContext(schemes=["bcrypt"], deprecated="auto")
SECRET_KEY = "devpulse-secret-key-change-in-production"
ALGORITHM = "HS256"

def get_password_hash(password):
    return PWD_CONTEXT.hash(password)

def verify_password(plain, hashed):
    return PWD_CONTEXT.verify(plain, hashed)