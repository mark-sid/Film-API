from database import get_session
from typing import Annotated
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import Depends
from hashlib import sha256
import enum


session_dep = Annotated[AsyncSession, Depends(get_session)]

class Role(enum.Enum):
    user = "user"
    admin = "admin"


def password_hashing(password: str) -> str:
    return sha256(password.encode()).hexdigest()


