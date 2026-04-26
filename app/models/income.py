from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Enum
from sqlalchemy.orm import relationship
from datetime import datetime
import enum
from app.db.base import Base

class IncomeStatus(str, enum.Enum):
    achieved = "achieved"
    pending = "pending"

class IncomeSource(Base):
    __tablename__ = "income_sources"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), index=True, nullable=False)
    name = Column(String(255), nullable=False)
    target_amount = Column(Float, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    entries = relationship("IncomeEntry", back_populates="source")

class IncomeEntry(Base):
    __tablename__ = "income_entries"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), index=True, nullable=False)
    source_id = Column(Integer, ForeignKey("income_sources.id"), index=True)
    amount = Column(Float, nullable=False)
    date = Column(DateTime, nullable=False)
    status = Column(Enum(IncomeStatus), default=IncomeStatus.achieved)
    created_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="incomes")
    source = relationship("IncomeSource", back_populates="entries")
