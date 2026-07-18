from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from src.modules.analyses.models import Analysis
from src.modules.analyses.repository import create_analysis, delete_analysis, get_analysis_by_id, get_user_analyses, update_analysis_result
from src.modules.analyses.schemas import AnalysisCreateSchema
from src.modules.analyses.service import analyze_resume_and_vacancy
from src.modules.auth import User
from src.modules.resumes.repository import get_resume_by_id
from src.modules.vacancies.repository import get_vacancy_by_id


async def start_analysis(
    db: AsyncSession,
    analysis_schema: AnalysisCreateSchema,
    current_user: User,
) -> Analysis:
    resume = await get_resume_by_id(
        db,
        analysis_schema.resume_id,
    )

    if resume is None:
        raise HTTPException(
            status_code=404,
            detail="Resume not found",
        )

    if resume.user_id != current_user.id:
        raise HTTPException(
            status_code=403,
            detail="Access denied",
        )

    vacancy = await get_vacancy_by_id(
        db,
        analysis_schema.vacancy_id,
    )

    if vacancy is None:
        raise HTTPException(
            status_code=404,
            detail="Vacancy not found",
        )

    if vacancy.user_id != current_user.id:
        raise HTTPException(
            status_code=403,
            detail="Access denied",
        )

    analysis = await create_analysis(
        db=db,
        analysis_shema=analysis_schema,
        user_id=current_user.id,
    )

    await update_analysis_result(
        db=db,
        analysis=analysis,
        status="processing",
    )

    try:
        result = analyze_resume_and_vacancy(
            resume=resume,
            vacancy=vacancy,
        )

        completed_analysis = await update_analysis_result(
            db=db,
            analysis=analysis,
            match_score=result["match_score"],
            missing_skills=result["missing_skills"],
            recommendations=result["recommendations"],
            cover_letter=result["cover_letter"],
            status="completed",
        )

        return completed_analysis

    except Exception as error:
        await update_analysis_result(
            db=db,
            analysis=analysis,
            status="failed",
        )

        raise HTTPException(
            status_code=500,
            detail="Analysis failed",
        ) from error


async def get_all_analyses(
    db: AsyncSession,
    current_user: User,
) -> list[Analysis]:
    analyses = await get_user_analyses(
        db=db,
        user_id=current_user.id,
    )

    return analyses


async def getting_analysis_by_id(
    db: AsyncSession,
    analysis_id: int,
    current_user: User,
) -> Analysis:
    analysis = await get_analysis_by_id(
        db=db,
        analysis_id=analysis_id,
    )

    if analysis is None:
        raise HTTPException(
            status_code=404,
            detail="Analysis not found",
        )

    if analysis.user_id != current_user.id:
        raise HTTPException(
            status_code=403,
            detail="Access denied",
        )

    return analysis


async def del_analysis(
    db: AsyncSession,
    analysis_id: int,
    current_user: User,
) -> None:
    analysis = await get_analysis_by_id(
        db=db,
        analysis_id=analysis_id,
    )

    if analysis is None:
        raise HTTPException(
            status_code=404,
            detail="Analysis not found",
        )

    if analysis.user_id != current_user.id:
        raise HTTPException(
            status_code=403,
            detail="Access denied",
        )

    await delete_analysis(
        db=db,
        analysis_id=analysis_id,
    )