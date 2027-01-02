from datetime import datetime, timedelta, timezone # import datetime
from jose import JWTError, jwt # import jwt
from passlib.context import CryptContext #import CryptContext
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session # import session
import os # import os

from database import get_db # import get_db function
import models # import models

SECRET_KEY = os.getenv("SECRET_KEY", "changeme-use-a-real-secret-in-production-please") # secret key should be unique
ALGORITHM = "HS256" # HS256 Algorithm
ACCESS_TOKEN_EXPIRE_MINUTES = 60 * 24 * 7   # Access token expiry time

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto") # pwd context
bearer_scheme = HTTPBearer() # bearer scheme


def hash_password(password: str) -> str:
    return pwd_context.hash(password) # function for hash password


def verify_password(plain: str, hashed: str) -> bool:
    return pwd_context.verify(plain, hashed) # verify password function


def create_access_token(data: dict) -> str:
    to_encode = data.copy() # to encode
    expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES) # token expire time
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)


def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme), # credentials
    db: Session = Depends(get_db), # database session
) -> models.User:
    token = credentials.credentials # token
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED, # status code
        detail="Invalid or expired token. Use valid token",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, SECRET_KEY=SECRET_KEY, algorithms=[ALGORITHM])
        user_id: str = payload.get("sub")
        if user_id is None:
            raise credentials_exception # credentials exception
    except JWTError:
        raise credentials_exception

    user = db.query(models.User).filter(models.User.id == user_id).first() # user
    if user is None:
        raise credentials_exception
    return user # return user
