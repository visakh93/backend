from sqlalchemy.orm import Session
from app.repositories.expense import expense_repo
from app.schemas.expense import ExpenseCreate

class ExpenseService:
    @staticmethod
    def create_expense(db: Session, *, obj_in: ExpenseCreate, user_id: int):
        return expense_repo.create(db, obj_in=obj_in, user_id=user_id)
        
    @staticmethod
    def get_expenses(db: Session, *, user_id: int, skip: int = 0, limit: int = 100):
        return expense_repo.get_by_user(db, user_id=user_id, skip=skip, limit=limit)
