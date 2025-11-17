# app/core/db.py
from sqlalchemy import Column, Integer
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import declarative_base, declared_attr, sessionmaker

from app.core.config import settings


class PreBase:
    """Абстрактная модель с общими полями."""
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    id = Column(Integer, primary_key=True)


Base = declarative_base(cls=PreBase)

engine = create_async_engine(settings.database_url)
AsyncSessionLocal = sessionmaker(engine, class_=AsyncSession)


async def get_async_session():
    async with AsyncSessionLocal() as async_session:
        yield async_session


async def create_first_superuser():
    """Создание первого суперпользователя при запуске приложения."""
    from app.crud.user import user_crud
    from app.schemas.user import UserCreate
    
    if (
        settings.first_superuser_email is not None and
        settings.first_superuser_password is not None
    ):
        async with AsyncSessionLocal() as session:
            existing_user = await user_crud.get_by_email(
                session, settings.first_superuser_email
            )
            if not existing_user:
                user_in = UserCreate(
                    email=settings.first_superuser_email,
                    password=settings.first_superuser_password,
                    is_superuser=True,
                    is_verified=True
                )
                await user_crud.create(session, obj_in=user_in)
                print("✅ Первый суперпользователь создан")
            else:
                print("ℹ️ Суперпользователь уже существует")