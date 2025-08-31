from pydantic import BaseModel, condecimal
from decimal import Decimal


class FilmSchema(BaseModel):
    title: str
    author: str
    rating: condecimal(ge=1.0, le=5.0)

