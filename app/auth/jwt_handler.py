from typing import Optional
from datetime import datetime, timedelta, UTC
from config import settings
from jose import JWTError, jwt
from fastapi import HTTPException, Request


SECRET_KEY = settings.SECRET_KEY
ALGORITHM = settings.ALGORITHM
ACCESS_TOKEN_EXPIRE_MINUTES = settings.ACCESS_TOKEN_EXPIRE_MINUTES

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.now(UTC) + expires_delta
    else:
        expire = datetime.now(UTC) + timedelta(minutes=15)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

    return encoded_jwt

def verify_token(token: str):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except JWTError:
        return None

def get_user_token(username):
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(data={"sub": username}, expires_delta=access_token_expires)

    return access_token

def authenticate_and_extract_payload(request: Request):
    access_token = request.cookies.get("access_token")

    if access_token is None:
        raise HTTPException(status_code=403, detail="Not authenticated")

    payload = verify_token(access_token)

    if payload is None:
        raise HTTPException(status_code=403, detail="Invalid token")

    return payload