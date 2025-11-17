# from pydantic import BaseSettings
# from typing import Optional


# class Settings(BaseSettings):
#     app_title: str
#     description: str
#     database_url: str
#     secret: str
#     algorithm: str
#     access_token_expire_minutes: int

#     first_superuser_email: Optional[str] = None
#     first_superuser_password: Optional[str] = None

#     class Config:
#         env_file = '.env'


# settings = Settings()
from pydantic import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    app_title: str = "QRKot"
    description: str = "Фонд поддержки котиков"
    database_url: str = "sqlite+aiosqlite:///./fastapi.db"  # Добавлено значение по умолчанию
    secret: str
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30

    first_superuser_email: Optional[str] = None
    first_superuser_password: Optional[str] = None

    class Config:
        env_file = '.env'


settings = Settings()