import datetime
from typing import List

from sqlalchemy import String, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.core.base import Base


class User(Base):
    __tablename__ = "users"
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    username: Mapped[str] = mapped_column(String(100), unique=True, index=True)
    hashed_password: Mapped[str] = mapped_column(String(255))
    created_at: Mapped[datetime.datetime] = mapped_column(
        DateTime,
        default=datetime.datetime.utcnow,
    )
    resumes = relationship(
        "Resume",
        back_populates="user",
    )
    vacancies = relationship(
        "Vacancy",
        back_populates="user",
    )
    applications = relationship(
        "Application",
        back_populates="user"
    )
    analyses = relationship(
        "Analysis",
        back_populates="user",
    )