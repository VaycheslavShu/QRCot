from datetime import datetime
from sqlalchemy import Column, DateTime, Integer, Boolean, func
from app.core.db import Base


class InvestmentBase(Base):
    """Абстрактная модель с общими полями для инвестиций."""
    
    __abstract__ = True
    
    full_amount = Column(Integer, nullable=False)
    invested_amount = Column(Integer, default=0)
    fully_invested = Column(Boolean, default=False)
    create_date = Column(DateTime, default=datetime.utcnow)
    close_date = Column(DateTime, nullable=True)