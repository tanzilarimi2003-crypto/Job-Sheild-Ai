
from pathlib import Path
from uuid import uuid4

from fastapi import APIRouter, Depends, File, HTTPException, UploadFile
from sqlalchemy.orm import Session

from database import get_db
from models.cv import CV
from models.user import User
from schemas.cv import CVResponse
from utils.dependencies import get_current_user


router = APIRouter(
    prefix="/api/cv",
    tags=["CV Management"]
)

UPLOAD_DIR = Path(__file__).resolve().parent.parent / "uploads"
ALLOWED_EXTENSIONS = {".pdf", ".docx"}
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10 MB


# Upload CV
@router.post("/upload", response_model=CVResponse)
async def upload_cv(
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    extension = Path(file.filename or "").suffix.lower()

    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Only PDF and DOCX files are allowed"
        )

    file_content = await file.read(MAX_FILE_SIZE + 1)

    if not file_content:
        raise HTTPException(
            status_code=400,
            detail="Uploaded file is empty"
        )

    if len(file_content) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=413,
            detail="File size cannot exceed 10 MB"
        )

    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

    saved_name = f"{uuid4().hex}{extension}"
    saved_path = UPLOAD_DIR / saved_name

    try:
        saved_path.write_bytes(file_content)

        new_cv = CV(
            user_id=current_user.id,
            file_name=Path(file.filename or "cv").name,
            file_path=str(saved_path)
        )

        db.add(new_cv)
        db.commit()
        db.refresh(new_cv)

        return new_cv

    except Exception:
        db.rollback()

        if saved_path.exists():
            saved_path.unlink()

        raise HTTPException(
            status_code=500,
            detail="Could not upload CV"
        )

    finally:
        await file.close()


# Get logged-in user's CVs
@router.get("/my-cvs", response_model=list[CVResponse])
def get_my_cvs(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    return (
        db.query(CV)
        .filter(CV.user_id == current_user.id)
        .order_by(CV.created_at.desc())
        .all()
    )
