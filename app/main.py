import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from fastapi import FastAPI
from routers import films, users
from config import settings
from fastapi import APIRouter


app = FastAPI(
    title=settings.api_name,
    description=settings.api_description,
    version=settings.api_version
)

main_router = APIRouter(prefix=settings.prefix)


main_router.include_router(films.router)
main_router.include_router(users.router)

app.include_router(main_router)