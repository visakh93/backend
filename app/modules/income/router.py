from typing import Any, List
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.api.deps import get_db, get_current_user
from app.models.user import User
from app.schemas.income import IncomeSourceCreate, IncomeSourceResponse, IncomeEntryCreate, IncomeEntryResponse
from app.services.income import IncomeService

router = APIRouter()

@router.post("/sources", response_model=IncomeSourceResponse)
def create_income_source(
    *,
    db: Session = Depends(get_db),
    source_in: IncomeSourceCreate,
    current_user: User = Depends(get_current_user),
) -> Any:
    return IncomeService.create_source(db, obj_in=source_in, user_id=current_user.id)

@router.get("/sources", response_model=List[IncomeSourceResponse])
def read_income_sources(
    db: Session = Depends(get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(get_current_user),
) -> Any:
    return IncomeService.get_sources(db, user_id=current_user.id, skip=skip, limit=limit)

@router.post("/entries", response_model=IncomeEntryResponse)
def create_income_entry(
    *,
    db: Session = Depends(get_db),
    entry_in: IncomeEntryCreate,
    current_user: User = Depends(get_current_user),
) -> Any:
    return IncomeService.create_entry(db, obj_in=entry_in, user_id=current_user.id)

@router.get("/entries", response_model=List[IncomeEntryResponse])
def read_income_entries(
    db: Session = Depends(get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(get_current_user),
) -> Any:
    return IncomeService.get_entries(db, user_id=current_user.id, skip=skip, limit=limit)
