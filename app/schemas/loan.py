from typing import Optional
from pydantic import BaseModel
from datetime import datetime
from app.models.loan import LoanStatus

class LoanBase(BaseModel):
    name: str
    lender_name: str
    type: Optional[str] = None
    original_amount: float
    outstanding_amount: float
    interest_rate: float
    emi: float
    start_date: datetime
    due_date: datetime

class LoanCreate(LoanBase):
    pass

class LoanUpdate(BaseModel):
    name: Optional[str] = None
    lender_name: Optional[str] = None
    outstanding_amount: Optional[float] = None
    interest_rate: Optional[float] = None
    emi: Optional[float] = None
    status: Optional[LoanStatus] = None

class LoanInDBBase(LoanBase):
    id: int
    user_id: int
    status: LoanStatus
    created_at: datetime

    model_config = {"from_attributes": True}

class LoanResponse(LoanInDBBase):
    pass

class LoanPaymentBase(BaseModel):
    amount: float
    payment_date: Optional[datetime] = None

class LoanPaymentCreate(LoanPaymentBase):
    pass

class LoanPaymentResponse(LoanPaymentBase):
    id: int
    loan_id: int
    
    model_config = {"from_attributes": True}
