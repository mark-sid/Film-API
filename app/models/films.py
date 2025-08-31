from sqlalchemy import CheckConstraint
from sqlalchemy.orm import Mapped, mapped_column
from database import Base
from decimal import Decimal

class FilmModel(Base):
    __tablename__= "films"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str]
    author: Mapped[str]
    rating: Mapped[Decimal] = mapped_column(CheckConstraint("rating >= 1.0 AND rating <= 5.0"))


