
from pydantic import BaseModel, Field


class FakeJobRequest(BaseModel):
    job_text: str = Field(
        min_length=20,
        max_length=50000,
        description="Complete job posting text"
    )


class FakeJobResponse(BaseModel):
    prediction: str
    decision_score: float
    is_fraudulent: bool
    message: str
