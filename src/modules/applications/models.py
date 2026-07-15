# 2. Сделай модель Application
# id user_id resume_id vacancy_id status notes created_at updated_at
# Связи:
# Application принадлежит одному User Application связан с одним Resume Application связан с одной Vacancy
# Внешние ключи:
# user_id → users.id resume_id → resumes.id vacancy_id → vacancies.id
# status по умолчанию:
# applied
from datetime import datetime
from sqlalchemy import String, Text, ForeignKey, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship
from src.core import Base


class Application(Base):
    __tablename__ = "applications"
    notes: Mapped[str] = mapped_column(Text)
    status: Mapped[str] = mapped_column(String(50), nullable=False, default="applied")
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
        back_populates="applications",
    )
    resume = relationship(
        "Resume",
        back_populates="applications",
    )

    vacancy = relationship(
        "Vacancy",
        back_populates="applications",
    )