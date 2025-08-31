from fastapi import HTTPException, Request, Response
from models.users import UserModel, get_user, check_admin_role
from schemas.users import UserSchema
from dependencies import session_dep, password_hashing, Role
from auth.authentication import authenticate
from auth.jwt_handler import get_user_token, authenticate_and_extract_payload
from sqlalchemy import update, delete, select

async def sign_up(session: session_dep, user_data: UserSchema):
    user = await get_user(session, user_data.username)

    if user:
        raise HTTPException(status_code=409, detail="Username already exists")

    password = password_hashing(user_data.password)

    new_user = UserModel(username=user_data.username,
                         hashed_password=password,
                         role=Role.user,
                         )

    session.add(new_user)
    await session.commit()

    return {"ok": True, "new_user_id": new_user.id}

async def sign_in(session: session_dep, user_data: UserSchema, response: Response):
    user = await get_user(session, user_data.username)

    if user:
        if await authenticate(user, user_data.password):
            access_token = get_user_token(username=user.username)

            response.set_cookie(key="access_token", value=access_token, httponly=True)
            return {"ok": True}

        raise HTTPException(status_code=401, detail="Invalid user password")

    raise HTTPException(status_code=404, detail="User not found")

async def read_users_me(request: Request):
    payload = authenticate_and_extract_payload(request)

    return {"username": payload["sub"]}

async def update_user(request: Request, response: Response, session: session_dep, user_data: UserSchema):
    payload = authenticate_and_extract_payload(request)
    username = payload["sub"]

    if user_data.username != username:
        existing_user = await get_user(session, user_data.username)
        if existing_user:
            raise HTTPException(status_code=409, detail="Username already exists")

    user_data.password = password_hashing(user_data.password)


    result = await session.execute(
        update(UserModel).where(UserModel.username == username).values(
            username=user_data.username,
            hashed_password=user_data.password
        )
    )

    if result.rowcount == 0:
        raise HTTPException(status_code=404, detail="User not found")

    await session.commit()

    access_token = get_user_token(username=user_data.username)

    response.set_cookie(key="access_token", value=access_token, httponly=True)

    return {"ok": True}

async def logout(request: Request, response: Response):
    access_token = request.cookies.get("access_token")

    if access_token is None:
        raise HTTPException(status_code=403, detail="Not authenticated")

    response.set_cookie(key="access_token", value="", httponly=True, expires=0)

    return {"ok": True}

async def get_users(session: session_dep, request: Request):
    payload = authenticate_and_extract_payload(request)
    await check_admin_role(session, payload)

    users = await session.execute(
        select(UserModel)
    )

    return {"ok": True, "users": users.scalars().all()}

