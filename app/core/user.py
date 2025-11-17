# #from fastapi import Depends
# from fastapi_users import FastAPIUsers
# from fastapi_users.authentication import CookieTransport, AuthenticationBackend
# from fastapi_users.authentication import JWTStrategy

# from app.models.user import User
# #from app.core.auth import get_current_user

# cookie_transport = CookieTransport(cookie_name="bonds", cookie_max_age=3600)

# SECRET = "SECRET"


# def get_jwt_strategy() -> JWTStrategy:
#     return JWTStrategy(secret=SECRET, lifetime_seconds=3600)


# auth_backend = AuthenticationBackend(
#     name="jwt",
#     transport=cookie_transport,
#     get_strategy=get_jwt_strategy,
# )

# fastapi_users = FastAPIUsers[User, int](
#     get_current_user,
#     [auth_backend],
# )

# current_user = fastapi_users.current_user()
# current_superuser = fastapi_users.current_user(superuser=True)
# # from typing import Optional
# # from fastapi import Depends, Request, HTTPException
# # from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

# # # УДАЛИТЕ этот импорт, так как он вызывает циклическую зависимость
# # # from app.core.auth import get_current_user

# # security = HTTPBearer()

# # # Перенесите функции работы с паролями ВНЕ класса или в отдельный модуль
# # from passlib.context import CryptContext

# # pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# # def get_password_hash(password: str) -> str:
# #     return pwd_context.hash(password)

# # def verify_password(plain_password: str, hashed_password: str) -> bool:
# #     return pwd_context.verify(plain_password, hashed_password)

# # # Оставьте только функции, которые не требуют циклических импортов
# # async def current_superuser(request: Request):
# #     # Временная реализация - позже замените на правильную
# #     # когда исправите циклические импорты
# #     from app.core.auth import get_current_user  # Ленивый импорт внутри функции
# #     user = await get_current_user(request)
# #     # Проверка что пользователь суперюзер
# #     if not user.is_superuser:
# #         raise HTTPException(status_code=403, detail="Not enough privileges")
# #     return user
from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

from app.core.auth import get_current_user

security = HTTPBearer()

async def current_user(credentials: HTTPAuthorizationCredentials = Depends(security)):
    return await get_current_user(credentials)

async def current_superuser(current_user=Depends(current_user)):
    if not current_user.is_superuser:
        raise HTTPException(status_code=403, detail="Not enough privileges")
    return current_user


from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)