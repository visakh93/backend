from pydantic import BaseModel

class DashboardResponse(BaseModel):
    monthly_income: float
    monthly_expenses: float
    net_savings: float
    net_cash_flow: float
    active_loans_count: int
    total_emi: float
