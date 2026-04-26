from sqlalchemy.orm import Session
from app.repositories.loan import loan_repo, loan_payment_repo
from app.schemas.loan import LoanCreate, LoanUpdate, LoanPaymentCreate
from app.models.loan import LoanStatus

class LoanService:
    @staticmethod
    def create_loan(db: Session, *, obj_in: LoanCreate, user_id: int):
        return loan_repo.create(db, obj_in=obj_in, user_id=user_id)
        
    @staticmethod
    def get_user_loans(db: Session, *, user_id: int, skip: int = 0, limit: int = 100):
        return loan_repo.get_by_user(db, user_id=user_id, skip=skip, limit=limit)
        
    @staticmethod
    def add_payment(db: Session, *, loan_id: int, obj_in: LoanPaymentCreate, user_id: int):
        loan = loan_repo.get(db, id=loan_id)
        if not loan or loan.user_id != user_id:
            return None
            
        payment = loan_payment_repo.create(db, obj_in=obj_in, loan_id=loan_id)
        
        # update outstanding amount
        loan.outstanding_amount -= payment.amount
        if loan.outstanding_amount <= 0:
            loan.status = LoanStatus.closed
        db.commit()
        
        return payment
