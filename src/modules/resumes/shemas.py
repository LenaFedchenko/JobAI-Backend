from datetime import datetime

from pydantic import BaseModel, ConfigDict


class ResumeCreateSchema(BaseModel):
    title: str
    text: str
    skills: str
    experience: str


class ResumeUpdateSchema(BaseModel):
    title: str | None = None
    text: str | None = None
    skills: str | None = None
    experience: str | None = None


class ResumeReadSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    text: str
    skills: str
    experience: str
    created_at: datetime
    updated_at: datetime