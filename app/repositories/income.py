from typing import List
from sqlalchemy.orm import Session
from app.repositories.base import CRUDBase
from app.models.income import IncomeSource, IncomeEntry
from app.schemas.income import IncomeSourceCreate, IncomeEntryCreate

class CRUDIncomeSource(CRUDBase[IncomeSource, IncomeSourceCreate, IncomeSourceCreate]):
    def get_by_user(self, db: Session, *, user_id: int, skip: int = 0, limit: int = 100) -> List[IncomeSource]:
        return db.query(self.model).filter(IncomeSource.user_id == user_id).offset(skip).limit(limit).all()

class CRUDIncomeEntry(CRUDBase[IncomeEntry, IncomeEntryCreate, IncomeEntryCreate]):
    def get_by_user(self, db: Session, *, user_id: int, skip: int = 0, limit: int = 100) -> List[IncomeEntry]:
        return db.query(self.model).filter(IncomeEntry.user_id == user_id).offset(skip).limit(limit).all()

income_source_repo = CRUDIncomeSource(IncomeSource)
income_entry_repo = CRUDIncomeEntry(IncomeEntry)
