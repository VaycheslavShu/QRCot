# from fastapi import APIRouter, Depends
# from sqlalchemy.ext.asyncio import AsyncSession

# from app.core.db import get_async_session
# from app.core.user import current_superuser, current_user
# from app.crud.donation import donation_crud
# from app.models.user import User
# from app.schemas.donation import (
#     DonationAdminDB, DonationCreate, DonationUserDB
# )

# router = APIRouter()


# @router.post(
#     '/',
#     response_model=DonationUserDB,
#     response_model_exclude_none=True,
# )
# async def create_new_donation(
#     donation: DonationCreate,
#     session: AsyncSession = Depends(get_async_session),
#     user: User = Depends(current_user),
# ):
#     """Сделать пожертвование."""
#     new_donation = await donation_crud.create_with_user(
#         session, donation, user.id
#     )
    
#     # Импортируем здесь чтобы избежать циклических импортов
#     from app.services.investment import invest_funds
#     await invest_funds(session)
    
#     await session.refresh(new_donation)
#     return new_donation


# @router.get(
#     '/',
#     response_model=list[DonationAdminDB],
#     response_model_exclude_none=True,
#     dependencies=[Depends(current_superuser)],
# )
# async def get_all_donations(
#     session: AsyncSession = Depends(get_async_session),
# ):
#     """Получить список всех пожертвований. Только для суперюзеров."""
#     donations = await donation_crud.get_multi(session)
#     return donations


# @router.get(
#     '/my',
#     response_model=list[DonationUserDB],
#     response_model_exclude_none=True,
# )
# async def get_my_donations(
#     session: AsyncSession = Depends(get_async_session),
#     user: User = Depends(current_user),
# ):
#     """Получить список моих пожертвований."""
#     donations = await donation_crud.get_by_user(session, user)
#     return donations
from typing import List
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.db import get_async_session
from app.core.user import current_superuser, current_user
from app.crud.donation import donation_crud
from app.models.user import User
from app.schemas.donation import (
    DonationAdminDB, DonationCreate, DonationUserDB
)

router = APIRouter()


@router.post(
    '/',
    response_model=DonationUserDB,
    response_model_exclude_none=True,
)
async def create_new_donation(
    donation: DonationCreate,
    session: AsyncSession = Depends(get_async_session),
    user: User = Depends(current_user),
):
    """Сделать пожертвование."""
    new_donation = await donation_crud.create_with_user(
        session, donation, user.id
    )
    
    # Импортируем здесь чтобы избежать циклических импортов
    from app.services.investment import invest_funds
    await invest_funds(session)
    
    await session.refresh(new_donation)
    return new_donation


@router.get(
    '/',
    response_model=List[DonationAdminDB],
    response_model_exclude_none=True,
    dependencies=[Depends(current_superuser)],
)
async def get_all_donations(
    session: AsyncSession = Depends(get_async_session),
):
    """Получить список всех пожертвований. Только для суперюзеров."""
    donations = await donation_crud.get_multi(session)
    return donations


@router.get(
    '/my',
    response_model=List[DonationUserDB],
    response_model_exclude_none=True,
)
async def get_my_donations(
    session: AsyncSession = Depends(get_async_session),
    user: User = Depends(current_user),
):
    """Получить список моих пожертвований."""
    donations = await donation_crud.get_by_user(session, user)
    return donations