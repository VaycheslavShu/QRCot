from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.db import get_async_session
from app.core.user import current_user, current_superuser
from app.crud.user import user_crud
from app.schemas.user import UserRead, UserUpdate

router = APIRouter()


@router.get(
    "/me",
    response_model=UserRead,
    summary="Users:Current User",
    responses={401: {"description": "Missing token or inactive user."}}
)
async def users_current_user(user=Depends(current_user)):
    return user


@router.patch(
    "/me",
    response_model=UserRead,
    summary="Users:Patch Current User",
    responses={
        400: {"description": "Bad Request"},
        401: {"description": "Missing token or inactive user."},
        422: {"description": "Validation Error"}
    }
)
async def users_patch_current_user(
    user_update: UserUpdate,
    db: AsyncSession = Depends(get_async_session),
    user=Depends(current_user)
):

    return await user_crud.update(db, db_obj=user, obj_in=user_update)


@router.get(
    "/{user_id}",
    response_model=UserRead,
    summary="Users:User",
    responses={
        401: {"description": "Missing token or inactive user."},
        403: {"description": "Not a superuser."},
        404: {"description": "The user does not exist."},
        422: {"description": "Validation Error"}
    }
)
async def users_user(
    user_id: int,
    db: AsyncSession = Depends(get_async_session),
    current_user=Depends(current_superuser)
):
    user = await user_crud.get(db, id=user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Пользователь не найден"
        )
    return user