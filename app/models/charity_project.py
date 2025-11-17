from sqlalchemy import Column, String, Text
from app.core.base import InvestmentBase

class CharityProject(InvestmentBase):
    __tablename__ = "charity_projects"
    name = Column(String(100), unique=True, index=True, nullable=False)
    description = Column(Text, nullable=False)