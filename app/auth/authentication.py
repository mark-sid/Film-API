from dependencies import password_hashing


async def authenticate(user, password):
    if user.hashed_password == password_hashing(password):
        return True

    return False