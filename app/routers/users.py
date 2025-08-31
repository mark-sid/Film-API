from fastapi import APIRouter
from controllers import users

router = APIRouter(tags=["User account management"])

get_started_router = APIRouter(tags=["Get started"])

get_started_router.post("/users/create", description="Controller to create user")(users.sign_up)
get_started_router.post("/users/login", description="Controller to login")(users.sign_in)

router.include_router(get_started_router)

router.post("/users/logout", description="Controller to logout")(users.logout)
router.get("/users", description="Controller to read user")(users.read_users_me)
router.get("/users/all", description="Controller to read all users")(users.get_users)
router.put("/users", description="Controller to update user data")(users.update_user)

