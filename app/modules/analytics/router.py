from typing import Any
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.api.deps import get_db, get_current_user
from app.models.user import User
from app.schemas.analytics import AnalyticsResponse
from app.services.analytics import AnalyticsService

router = APIRouter()

@router.get("/", response_model=AnalyticsResponse)
def read_analytics(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> Any:
    return AnalyticsService.get_analytics_data(db, user_id=current_user.id)
