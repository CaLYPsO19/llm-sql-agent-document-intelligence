import os
from dotenv import load_dotenv
from sqlalchemy import create_engine

load_dotenv()

class DevelopmentConfig:
    DEBUG = True
    # SECRET_KEY = os.getenv('SECRET_KEY')
    
    DB_USER = os.getenv("DB_USER")
    DB_PASSWORD = os.getenv("DB_PASSWORD")
    DB_HOST = os.getenv("DB_HOST")
    DB_PORT = os.getenv("DB_PORT")
    DB_NAME = os.getenv("DB")
    DB_DIALECT = os.getenv("DB_dialect")

    SQLALCHEMY_DATABASE_URI = (
        f"{DB_DIALECT}+pymysql://{DB_USER}:{DB_PASSWORD}"
        f"@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False
    JSON_ERRORS = True

