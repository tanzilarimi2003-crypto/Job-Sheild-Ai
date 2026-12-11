
from pydantic import BaseModel


class CVAnalysisResponse(BaseModel):
    cv_id: int
    file_name: str

    skills: list[str]
    education: list[str]
    experience: list[str]

    total_skills: int

    suggestions: list[str]

    completeness: dict[str, str]
