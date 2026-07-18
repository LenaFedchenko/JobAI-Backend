
from datetime import datetime

from sqlalchemy import String, Text, Integer, ForeignKey, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.core import Base
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from src.modules.analyses.models import Analysis
    from src.modules.applications.models import Application
    from src.modules.auth.models import User


class Vacancy(Base):
    __tablename__ = "vacancies"
    title: Mapped[str] = mapped_column(String(255), nullable=False)
    company: Mapped[str] = mapped_column(String(255), nullable=False)
    description: Mapped[str] = mapped_column(Text, nullable=False)
    requirements: Mapped[str] = mapped_column(Text, nullable=False)
    salary: Mapped[int] = mapped_column(Integer, nullable=False)
    location: Mapped[str] = mapped_column(String(255), nullable=False)
    work_format: Mapped[str] = mapped_column(String(50), nullable=False)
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
    user = relationship(
        "User",
        back_populates="vacancies",
    )
    applications = relationship(
        "Application",
        back_populates="vacancy",
    )
    analyses: Mapped[list["Analysis"]] = relationship(
        "Analysis",
        back_populates="vacancy",
    )