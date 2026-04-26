from typing import Optional
from pydantic import BaseModel
from datetime import datetime
from app.models.income import IncomeStatus

class IncomeSourceBase(BaseModel):
    name: str
    target_amount: float

class IncomeSourceCreate(IncomeSourceBase):
    pass

class IncomeSourceResponse(IncomeSourceBase):
    id: int
    user_id: int
    created_at: datetime

    model_config = {"from_attributes": True}

class IncomeEntryBase(BaseModel):
    source_id: Optional[int] = None
    amount: float
    date: datetime
    status: IncomeStatus = IncomeStatus.achieved

class IncomeEntryCreate(IncomeEntryBase):
    pass

class IncomeEntryUpdate(BaseModel):
    amount: Optional[float] = None
    status: Optional[IncomeStatus] = None
    date: Optional[datetime] = None

class IncomeEntryResponse(IncomeEntryBase):
    id: int
    user_id: int
    created_at: datetime

    model_config = {"from_attributes": True}
