
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from models.cv import CV
from models.user import User
from schemas.cv_analysis import CVAnalysisResponse
from services.cv_analysis_service import analyze_cv_file
from utils.dependencies import get_current_user


router = APIRouter(
    prefix="/api/cv-analysis",
    tags=["CV Analysis"]
)


@router.post("/{cv_id}/analyze", response_model=CVAnalysisResponse)
def analyze_uploaded_cv(
    cv_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    cv = (
        db.query(CV)
        .filter(
            CV.id == cv_id,
            CV.user_id == current_user.id
        )
        .first()
    )

    if not cv:
        raise HTTPException(
            status_code=404,
            detail="CV not found"
        )

    if not cv.file_path:
        raise HTTPException(
            status_code=400,
            detail="CV file path not available"
        )

    try:
        result = analyze_cv_file(cv.file_path)

        return {
            "cv_id": cv.id,
            "file_name": cv.file_name,
            **result
        }

    except FileNotFoundError:
        raise HTTPException(
            status_code=404,
            detail="Uploaded CV file not found"
        )

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="CV analysis failed"
        )
