from typing import Optional
from pydantic import BaseModel
from datetime import datetime
from app.models.expense import ExpensePriority

class ExpenseBase(BaseModel):
    name: str
    category: str
    amount: float
    date: datetime
    payment_method: Optional[str] = None
    priority: ExpensePriority = ExpensePriority.essential

class ExpenseCreate(ExpenseBase):
    pass

class ExpenseUpdate(BaseModel):
    name: Optional[str] = None
    category: Optional[str] = None
    amount: Optional[float] = None
    date: Optional[datetime] = None
    payment_method: Optional[str] = None
    priority: Optional[ExpensePriority] = None

class ExpenseResponse(ExpenseBase):
    id: int
    user_id: int
    created_at: datetime

    model_config = {"from_attributes": True}
