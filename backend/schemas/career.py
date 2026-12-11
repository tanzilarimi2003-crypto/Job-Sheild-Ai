
from pydantic import BaseModel, Field


class CareerRequest(BaseModel):

    skills: str = Field(
        min_length=2,
        max_length=10000,
        description="User skills separated by commas"
    )


class CareerRecommendation(BaseModel):

    career_path: str
    score: float
    matched_skills: list[str]
    missing_skills: list[str]
    recommended_tools: list[str]
    description: str


class CareerResponse(BaseModel):

    detected_skills: list[str]
    total_skills: int
    recommendations: list[CareerRecommendation]
