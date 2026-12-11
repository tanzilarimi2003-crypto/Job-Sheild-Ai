
from pydantic import BaseModel, Field


class JobMatchingRequest(BaseModel):

    resume: str = Field(
        min_length=20,
        max_length=50000
    )

    job_description: str = Field(
        min_length=20,
        max_length=50000
    )


class JobMatchingResponse(BaseModel):

    semantic_score: float
    skill_coverage: float
    final_score: float
    recommendation: str

    matched_skills: list[str]
    missing_skills: list[str]

    resume_skills_count: int
    required_skills_count: int
