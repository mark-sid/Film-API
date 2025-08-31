import os
from dotenv import load_dotenv

# Loading .env file
load_dotenv()


class Settings:
    # API description
    api_name = "Film API"
    api_version = "v1"
    api_description= "API to work with films"
    # API prefix
    prefix = "/api/" + api_version
    # Database url
    database_url = os.environ.get("DATABASE_URL")
    # api auth variables
    SECRET_KEY = os.environ.get("SECRET_KEY")
    ALGORITHM = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES = 30

settings = Settings()


