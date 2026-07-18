
from datetime import datetime
from sqlalchemy import String, Text, ForeignKey, DateTime, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship
from src.core import Base


class Analysis(Base):
    __tablename__ = "analyses"
    match_score: Mapped[int | None] = mapped_column(Integer)
    missing_skills: Mapped[str | None] = mapped_column(String, nullable=True)
    recommendations: Mapped[str | None] = mapped_column(Text, nullable=True)
    cover_letter: Mapped[str | None] = mapped_column(Text, nullable=True)
    status: Mapped[str] = mapped_column(String, nullable=False, default="pending")

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
    )
    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        nullable=False,
    )
    resume_id: Mapped[int] = mapped_column(
        ForeignKey("resumes.id"),
        nullable=False,
    )

    vacancy_id: Mapped[int] = mapped_column(
        ForeignKey("vacancies.id"),
        nullable=False,
    )
    user = relationship(
        "User",
        back_populates="analyses",
    )

    resume = relationship(
        "Resume",
        back_populates="analyses",
    )

    vacancy = relationship(
        "Vacancy",
        back_populates="analyses",
    )