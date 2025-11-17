from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field


class DonationBase(BaseModel):
    full_amount: int = Field(..., gt=0)
    comment: Optional[str] = None


class DonationCreate(DonationBase):
    pass


class DonationUserDB(DonationBase):
    id: int
    create_date: datetime

    class Config:
        orm_mode = True


class DonationDB(DonationUserDB):
    invested_amount: int
    fully_invested: bool
    close_date: Optional[datetime]
    user_id: int

    class Config:
        orm_mode = True


class DonationAdminDB(DonationDB):
    pass