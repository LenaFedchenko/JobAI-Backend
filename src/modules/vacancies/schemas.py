from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class VacancyCreateSchema(BaseModel):
    title: str = Field(min_length=1, max_length=255)
    company: str = Field(min_length=1, max_length=255)
    description: str = Field(min_length=1)
    requirements: str = Field(min_length=1)
    salary: int
    location: str = Field(min_length=1, max_length=255)
    work_format: str = Field(min_length=1, max_length=50)


class VacancyUpdateSchema(BaseModel):
    title: str | None = None
    company: str | None = None
    description: str | None = None
    requirements: str | None = None
    salary: int | None = None
    location: str | None = None
    work_format: str | None = None


class VacancyReadSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    company: str
    description: str
    requirements: str
    salary: int
    location: str
    work_format: str
    created_at: datetime
    updated_at: datetime