import datetime

from sqlalchemy import select, delete
from sqlalchemy.ext.asyncio import AsyncSession
from src.modules.analyses import Analysis
from src.modules.analyses.schemas import AnalysisCreateSchema

async def create_analysis(
        db: AsyncSession,
        analysis_shema: AnalysisCreateSchema,
        user_id: int
):
    analysis = Analysis(
        user_id=user_id,
        resume_id=analysis_shema.resume_id,
        vacancy_id=analysis_shema.vacancy_id,
        match_score = None,
        missing_skills = None,
        recommendations = None,
        cover_letter = None,
        status = "pending",
    )
    db.add(analysis)
    await db.commit()
    await db.refresh(analysis)
    return analysis

async def get_user_analyses(
        db: AsyncSession,
        user_id: int
):
    stmt = select(Analysis).where(Analysis.user_id == user_id)
    result = await db.execute(stmt)
    return list(result.scalars().all())

async def get_analysis_by_id(
        db: AsyncSession,
        analysis_id: int
):
    stmt = select(Analysis).where(Analysis.id == analysis_id)
    result = await db.execute(stmt)
    return result.scalars().first()

async def update_analysis_result(
        db: AsyncSession,
        analysis: Analysis,
        match_score: int | None = None,
        missing_skills: str | None = None,
        recommendations: str | None = None,
        cover_letter: str | None = None,
        status: str | None = None,
):
    if match_score is not None:
        analysis.match_score = match_score

    if missing_skills is not None:
        analysis.missing_skills = missing_skills

    if recommendations is not None:
        analysis.recommendations = recommendations

    if cover_letter is not None:
        analysis.cover_letter = cover_letter

    if status is not None:
        analysis.status = status
    analysis.updated_at = datetime.datetime.utcnow()
    await db.commit()
    await db.refresh(analysis)
    return analysis

async def delete_analysis(
        db: AsyncSession,
        analysis_id: int
):
    stmt = delete(Analysis).where(Analysis.id == analysis_id)
    await db.execute(stmt)
    await db.commit()
