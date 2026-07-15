from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class ApplicationCreateSchema(BaseModel):
    resume_id: int
    vacancy_id: int

    status: str = Field(
        default="applied",
        min_length=1,
        max_length=50,
    )

    notes: str | None = Field(
        default=None,
        min_length=1,
    )


class ApplicationUpdateSchema(BaseModel):
    status: str | None = Field(
        default=None,
        min_length=1,
        max_length=50,
    )

    notes: str | None = Field(
        default=None,
        min_length=1,
    )


class ApplicationReadSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    resume_id: int
    vacancy_id: int
    status: str
    notes: str | None
    created_at: datetime
    updated_at: datetime