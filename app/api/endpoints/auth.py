from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.db import get_async_session
from app.crud.user import user_crud
from app.schemas.user import UserCreate, UserRead


router = APIRouter()


@router.post(
    '/register',
    response_model=UserRead,
    response_model_exclude_none=True,
    status_code=status.HTTP_201_CREATED
)
async def register(
    user_in: UserCreate,
    session: AsyncSession = Depends(get_async_session),
):
    """Регистрация нового пользователя."""
    if len(user_in.password) < 3:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail='Пароль должен содержать минимум 3 символа'
        )
    
    existing_user = await user_crud.get_by_email(session, user_in.email)
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail='Пользователь с таким email уже существует!'
        )

    new_user = await user_crud.create(session, user_in)
    return new_user
# from fastapi import APIRouter, Depends, HTTPException, status
# from sqlalchemy.ext.asyncio import AsyncSession
# from pydantic import ValidationError

# from app.core.db import get_async_session
# from app.crud.user import user_crud
# from app.schemas.user import UserCreate, UserRead


# router = APIRouter()


# @router.post(
#     '/register',
#     response_model=UserRead,
#     response_model_exclude_none=True,
#     status_code=status.HTTP_201_CREATED
# )
# async def register(
#     user_in: UserCreate,
#     session: AsyncSession = Depends(get_async_session),
# ):
#     """Регистрация нового пользователя."""
#     # Валидация происходит на уровне параметра user_in: UserCreate
#     # FastAPI автоматически вернет 422 при ошибках валидации
    
#     # Если мы дошли сюда, значит валидация прошла успешно
#     existing_user = await user_crud.get_by_email(session, user_in.email)
#     if existing_user:
#         raise HTTPException(
#             status_code=status.HTTP_400_BAD_REQUEST,
#             detail='Пользователь с таким email уже существует!'
#         )

#     new_user_data = await user_crud.create(session, user_in)
#     return UserRead(**new_user_data)