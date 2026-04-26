from typing import Any, List
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.api.deps import get_db, get_current_user
from app.models.user import User
from app.schemas.expense import ExpenseCreate, ExpenseResponse
from app.services.expense import ExpenseService

router = APIRouter()

@router.post("/", response_model=ExpenseResponse)
def create_expense(
    *,
    db: Session = Depends(get_db),
    expense_in: ExpenseCreate,
    current_user: User = Depends(get_current_user),
) -> Any:
    return ExpenseService.create_expense(db, obj_in=expense_in, user_id=current_user.id)

@router.get("/", response_model=List[ExpenseResponse])
def read_expenses(
    db: Session = Depends(get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(get_current_user),
) -> Any:
    return ExpenseService.get_expenses(db, user_id=current_user.id, skip=skip, limit=limit)
