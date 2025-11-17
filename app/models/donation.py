from sqlalchemy import Column, ForeignKey, Integer, Text
from sqlalchemy.orm import relationship

from app.core.base import InvestmentBase


class Donation(InvestmentBase):
    __tablename__ = "donations"

    user_id = Column(Integer, ForeignKey("user.id"))
    comment = Column(Text, nullable=True)
    user = relationship("User", back_populates="donations")