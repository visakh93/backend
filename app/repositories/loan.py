from typing import List, Optional
from sqlalchemy.orm import Session
from app.repositories.base import CRUDBase
from app.models.loan import Loan, LoanPayment
from app.schemas.loan import LoanCreate, LoanUpdate

class CRUDLoan(CRUDBase[Loan, LoanCreate, LoanUpdate]):
    def get_by_user(self, db: Session, *, user_id: int, skip: int = 0, limit: int = 100) -> List[Loan]:
        return db.query(self.model).filter(Loan.user_id == user_id).offset(skip).limit(limit).all()

loan_repo = CRUDLoan(Loan)

class CRUDLoanPayment(CRUDBase[LoanPayment, LoanPayment, LoanPayment]):
    def get_by_loan(self, db: Session, *, loan_id: int, skip: int = 0, limit: int = 100) -> List[LoanPayment]:
        return db.query(self.model).filter(LoanPayment.loan_id == loan_id).offset(skip).limit(limit).all()

loan_payment_repo = CRUDLoanPayment(LoanPayment)
