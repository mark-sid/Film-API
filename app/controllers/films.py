from fastapi import HTTPException, Request
from sqlalchemy import select, delete, update
from models.films import FilmModel
from schemas.films import FilmSchema
from dependencies import session_dep, Role
from models.users import check_admin_role, get_user
from auth.jwt_handler import authenticate_and_extract_payload
import random

async def add_film(session: session_dep, request: Request, film_data: FilmSchema):
    payload = authenticate_and_extract_payload(request)
    await check_admin_role(session, payload)

    new_film = FilmModel(title=film_data.title,
                         author=film_data.author,
                         rating=film_data.rating
                         )
    session.add(new_film)
    await session.commit()

    return {"ok": True, "new_film_id": new_film.id}

async def get_films(session: session_dep, request: Request):
    authenticate_and_extract_payload(request)
    films = await session.execute(
        select(FilmModel)
    )

    return {"ok": True, "films": films.scalars().all()}

async def get_film(session: session_dep, film_id: int, request: Request):
    authenticate_and_extract_payload(request)
    film = await session.get(FilmModel, film_id)

    if film:
        return {"ok": True, "film": film}

    raise HTTPException(status_code=404, detail="Film not found")

async def delete_film(session: session_dep, film_id: int, request: Request):
    payload = authenticate_and_extract_payload(request)
    await check_admin_role(session, payload)

    film = (
        await session.execute(
            select(FilmModel).where(FilmModel.id == film_id)
        )
    ).scalar_one_or_none()

    if not film:
        raise HTTPException(status_code=404, detail="Film not found")

    await session.delete(film)
    await session.commit()

    return {"ok": True}

async def update_film(session: session_dep, film_id: int, film_data: FilmSchema, request: Request):
    payload = authenticate_and_extract_payload(request)
    await check_admin_role(session, payload)

    result = await session.execute(
        update(FilmModel).where(FilmModel.id == film_id).values(film_data.model_dump())
    )
    if result.rowcount == 0:
        raise HTTPException(status_code=404, detail="Film not found")

    await session.commit()

    return {"ok": True}

async def get_best_films(session: session_dep, limit: int, request: Request):
    authenticate_and_extract_payload(request)
    films = await session.execute(
        select(FilmModel).order_by(FilmModel.rating.desc()).limit(limit)
    )

    if not films:
        raise HTTPException(status_code=404, detail="No films found")

    return {"ok": True, "films": films.scalars().all()}


