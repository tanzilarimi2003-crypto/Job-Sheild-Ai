
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_db
from models.history import History
from models.user import User
from schemas.history import HistoryResponse
from utils.dependencies import get_current_user


router = APIRouter(
    prefix="/api/history",
    tags=["Activity History"]
)


# Get logged-in user's activity history
@router.get("/", response_model=list[HistoryResponse])
def get_history(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    history = (
        db.query(History)
        .filter(History.user_id == current_user.id)
        .order_by(History.created_at.desc())
        .all()
    )

    return history
