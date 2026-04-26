from typing import Dict, List, Optional
from pydantic import BaseModel

class MonthlyTrend(BaseModel):
    month: str
    income: float
    expense: float

class CategoryBreakdown(BaseModel):
    category: str
    amount: float

class Insight(BaseModel):
    type: str
    message: str

class AnalyticsResponse(BaseModel):
    income_vs_expenses: List[MonthlyTrend]
    expense_breakdown: List[CategoryBreakdown]
    insights: List[Insight]
