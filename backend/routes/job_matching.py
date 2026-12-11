
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from models.history import History
from models.user import User
from schemas.job_matching import (
    JobMatchingRequest,
    JobMatchingResponse
)
from services.job_matching_service import match_job
from utils.dependencies import get_current_user


router = APIRouter(
    prefix="/api/job-matching",
    tags=["Job Matching"]
)


@router.post("/predict", response_model=JobMatchingResponse)
def predict_job_match(
    request: JobMatchingRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    try:

        result = match_job(
            request.resume,
            request.job_description
        )

        # Save prediction history
        history = History(
            user_id=current_user.id,
            activity_type="Job Matching",
            input_data=request.resume,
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
            detail="Job matching failed"
        )
