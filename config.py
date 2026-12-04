
from urllib.parse import quote_plus


class Config:

    SECRET_KEY = "smart-campus-development-key"
    DB_USER = "root"
    DB_PASSWORD = "root" 
    DB_HOST = "localhost"
    DB_NAME = "smart_campus_db"

    SQLALCHEMY_DATABASE_URI = (
        f"mysql+pymysql://{DB_USER}:"
        f"{quote_plus(DB_PASSWORD)}@{DB_HOST}/{DB_NAME}"
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False
