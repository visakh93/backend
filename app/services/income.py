from sqlalchemy.orm import Session
from app.repositories.income import income_source_repo, income_entry_repo
from app.schemas.income import IncomeSourceCreate, IncomeEntryCreate

class IncomeService:
    @staticmethod
    def create_source(db: Session, *, obj_in: IncomeSourceCreate, user_id: int):
        return income_source_repo.create(db, obj_in=obj_in, user_id=user_id)
        
    @staticmethod
    def get_sources(db: Session, *, user_id: int, skip: int = 0, limit: int = 100):
        return income_source_repo.get_by_user(db, user_id=user_id, skip=skip, limit=limit)

    @staticmethod
    def create_entry(db: Session, *, obj_in: IncomeEntryCreate, user_id: int):
        return income_entry_repo.create(db, obj_in=obj_in, user_id=user_id)

    @staticmethod
    def get_entries(db: Session, *, user_id: int, skip: int = 0, limit: int = 100):
        return income_entry_repo.get_by_user(db, user_id=user_id, skip=skip, limit=limit)
