from sqlalchemy.orm import Mapped, mapped_column
from database import Base
from dependencies import Role
from sqlalchemy import Enum as SQLAlchemyEnum, select
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException


class UserModel(Base):
    __tablename__= "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(unique=True, index=True)
    hashed_password: Mapped[str]
    role: Mapped[Role] = mapped_column(SQLAlchemyEnum(Role))


async def get_user(session: AsyncSession, username: str = None):
    if username:
        user = await session.execute(
            select(UserModel).where(UserModel.username == username)
        )

        return user.scalars().first()


async def check_admin_role(session: AsyncSession,payload: dict):
    user = await get_user(session, payload["sub"])
    user_role = user.role

    if user_role != Role.admin:
        raise HTTPException(status_code=403)

