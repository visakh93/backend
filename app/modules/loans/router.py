from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.api.deps import get_db, get_current_user
from app.models.user import User
from app.schemas.loan import LoanCreate, LoanResponse, LoanPaymentCreate, LoanPaymentResponse
from app.services.loan import LoanService
from app.repositories.loan import loan_repo

router = APIRouter()

@router.post("/", response_model=LoanResponse)
def create_loan(
    *,
    db: Session = Depends(get_db),
    loan_in: LoanCreate,
    current_user: User = Depends(get_current_user),
) -> Any:
    return LoanService.create_loan(db, obj_in=loan_in, user_id=current_user.id)

@router.get("/", response_model=List[LoanResponse])
def read_loans(
    db: Session = Depends(get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(get_current_user),
) -> Any:
    return LoanService.get_user_loans(db, user_id=current_user.id, skip=skip, limit=limit)

@router.post("/{loan_id}/payments", response_model=LoanPaymentResponse)
def add_loan_payment(
    *,
    db: Session = Depends(get_db),
    loan_id: int,
    payment_in: LoanPaymentCreate,
    current_user: User = Depends(get_current_user),
) -> Any:
    payment = LoanService.add_payment(db, loan_id=loan_id, obj_in=payment_in, user_id=current_user.id)
    if not payment:
        raise HTTPException(status_code=404, detail="Loan not found or unauthorized")
    return payment
