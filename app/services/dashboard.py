from sqlalchemy.orm import Session
from sqlalchemy import func
from datetime import datetime, timedelta
from app.models.income import IncomeEntry
from app.models.expense import Expense
from app.models.loan import Loan, LoanStatus

class DashboardService:
    @staticmethod
    def get_dashboard_data(db: Session, user_id: int):
        now = datetime.utcnow()
        start_of_month = now.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
        
        # Monthly Income
        monthly_income = db.query(func.sum(IncomeEntry.amount)).filter(
            IncomeEntry.user_id == user_id,
            IncomeEntry.date >= start_of_month
        ).scalar() or 0.0

        # Monthly Expenses
        monthly_expenses = db.query(func.sum(Expense.amount)).filter(
            Expense.user_id == user_id,
            Expense.date >= start_of_month
        ).scalar() or 0.0
        
        net_cash_flow = monthly_income - monthly_expenses
        net_savings = net_cash_flow  # Simplified for this example
        
        # Active Loans
        active_loans = db.query(Loan).filter(
            Loan.user_id == user_id,
            Loan.status == LoanStatus.active
        ).all()
        
        active_loans_count = len(active_loans)
        total_emi = sum(loan.emi for loan in active_loans)
        
        return {
            "monthly_income": monthly_income,
            "monthly_expenses": monthly_expenses,
            "net_savings": net_savings,
            "net_cash_flow": net_cash_flow,
            "active_loans_count": active_loans_count,
            "total_emi": total_emi
        }
