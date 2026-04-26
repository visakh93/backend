from typing import List
from sqlalchemy import String, Integer, Column, Float, DateTime, ForeignKey, Enum
from sqlalchemy.orm import relationship
from datetime import datetime
import enum
from app.db.base import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    full_name = Column(String(255))
    created_at = Column(DateTime, default=datetime.utcnow)
    is_active = Column(Integer, default=1)
    
    loans = relationship("Loan", back_populates="user")
    incomes = relationship("IncomeEntry", back_populates="user")
    expenses = relationship("Expense", back_populates="user")
