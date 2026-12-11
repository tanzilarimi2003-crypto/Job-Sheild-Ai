
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from models.history import History
from models.user import User
from schemas.fake_job import FakeJobRequest, FakeJobResponse
from utils.dependencies import get_current_user
from services.fake_job_service import predict_fake_job


router = APIRouter(
    prefix="/api/fake-job",
    tags=["Fake Job Detection"]
)


@router.post("/predict", response_model=FakeJobResponse)
def detect_fake_job(
    request: FakeJobRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    try:

        result = predict_fake_job(request.job_text)

        # Save prediction history
        history = History(
            user_id=current_user.id,
            activity_type="Fake Job Detection",
            input_data=request.job_text,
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
            detail="Fake job detection failed"
        )
