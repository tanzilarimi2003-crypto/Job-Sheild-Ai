
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from models.history import History
from models.user import User
from schemas.career import CareerRequest, CareerResponse
from services.career_service import get_career_recommendations
from utils.dependencies import get_current_user


router = APIRouter(
    prefix="/api/career",
    tags=["Career Recommendation"]
)


@router.post("/recommend", response_model=CareerResponse)
def recommend_career(
    request: CareerRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    try:

        result = get_career_recommendations(request.skills)

        # Save recommendation history
        history = History(
            user_id=current_user.id,
            activity_type="Career Recommendation",
            input_data=request.skills,
            result_data=str(result)
        )

        db.add(history)
        db.commit()

        return result

    except ValueError as error:

        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception:

        db.rollback()

        raise HTTPException(
            status_code=500,
            detail="Career recommendation failed"
        )
