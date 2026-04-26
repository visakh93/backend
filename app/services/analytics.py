from sqlalchemy.orm import Session
from sqlalchemy import func
from datetime import datetime
from app.models.income import IncomeEntry
from app.models.expense import Expense
from app.models.loan import Loan, LoanStatus

class AnalyticsService:
    @staticmethod
    def get_analytics_data(db: Session, user_id: int):
        # 1. Income vs Expenses (simplified: grouping by month requires DB specific functions, we'll do a simple sum for now)
        # 2. Expense Breakdown
        expense_breakdown_raw = db.query(
            Expense.category, func.sum(Expense.amount).label("total")
        ).filter(Expense.user_id == user_id).group_by(Expense.category).all()
        
        expense_breakdown = [{"category": row[0], "amount": row[1]} for row in expense_breakdown_raw]
        
        # 3. Smart Insights Engine
        insights = []
        
        # Check overdue loans
        overdue_loans = db.query(Loan).filter(
            Loan.user_id == user_id, 
            Loan.status == LoanStatus.active,
            Loan.due_date < datetime.utcnow()
        ).count()
        if overdue_loans > 0:
            insights.append({"type": "alert", "message": f"You have {overdue_loans} overdue loan(s). Please check them."})
            
        # Check high expenses
        total_expense = sum(item["amount"] for item in expense_breakdown)
        if total_expense > 0:
            insights.append({"type": "suggestion", "message": "Consider reviewing your top expense categories to improve savings."})
            
        return {
            "income_vs_expenses": [],  # In a real app, query by month
            "expense_breakdown": expense_breakdown,
            "insights": insights
        }
