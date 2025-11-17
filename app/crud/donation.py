from typing import List
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.crud.base import CRUDBase
from app.models.donation import Donation
from app.models.user import User
from app.schemas.donation import DonationCreate


class CRUDDonation(CRUDBase):
    
    def __init__(self):
        super().__init__(Donation)
    
    async def create_with_user(
        self, session: AsyncSession, obj_in: DonationCreate, user_id: int
    ) -> Donation:
        """Создать пожертвование с привязкой к пользователю."""
        obj_in_data = obj_in.dict()
        db_obj = Donation(
            **obj_in_data,
            user_id=user_id,
        )
        session.add(db_obj)
        await session.commit()
        await session.refresh(db_obj)
        return db_obj
    
    async def get_by_user(
        self, session: AsyncSession, user: User
    ) -> List[Donation]:
        """Получить пожертвования пользователя."""
        donations = await session.execute(
            select(Donation).where(
                Donation.user_id == user.id
            )
        )
        return donations.scalars().all()

    async def get_multi_not_fully_invested(
        self, session: AsyncSession
    ) -> List[Donation]:
        """Получить не полностью инвестированные пожертвования."""
        donations = await session.execute(
            select(Donation).where(
                Donation.fully_invested == False
            ).order_by(Donation.create_date)
        )
        return donations.scalars().all()


donation_crud = CRUDDonation()