import datetime
from pydantic import BaseModel, ConfigDict

class AnalysisCreateSchema(BaseModel):
    resume_id: int
    vacancy_id: int

class AnalysisReadSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    user_id: int
    resume_id: int
    vacancy_id: int
    match_score: None | int
    missing_skills: str | None
    recommendations: str | None
    cover_letter: str | None
    status: str
    created_at: datetime.datetime
    updated_at: datetime.datetime