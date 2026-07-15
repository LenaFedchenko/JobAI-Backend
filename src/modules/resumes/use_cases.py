from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from src.modules.auth import User
from src.modules.resumes import Resume
from src.modules.resumes.repository import (
    get_user_resumes,
    get_resume_by_id,
    create_resume,
    update_resume,
    delete_resume,
)
from .shemas import ResumeCreateSchema, ResumeUpdateSchema


async def get_resumes(
    db: AsyncSession,
    current_user: User,
) -> list[Resume]:
    resumes = await get_user_resumes(
        db=db,
        user_id=current_user.id,
    )

    return resumes


async def get_resume(
    db: AsyncSession,
    resume_id: int,
    current_user: User,
) -> Resume:
    resume = await get_resume_by_id(
        db=db,
        resume_id=resume_id,
    )

    if resume is None:
        raise HTTPException(status_code=404, detail="Resume not found")

    if resume.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Access denied")

    return resume


async def creating_resume_use(
    db: AsyncSession,
    resume: ResumeCreateSchema,
    current_user: User,
) -> Resume:
    created_resume = await create_resume(
        db=db,
        user_id=current_user.id,
        title=resume.title,
        text=resume.text,
        skills=resume.skills,
        experience=resume.experience,
    )

    return created_resume


async def update_resume_use(
    db: AsyncSession,
    resume_id: int,
    data: ResumeUpdateSchema,
    current_user: User,
) -> Resume:
    resume = await get_resume_by_id(
        db=db,
        resume_id=resume_id,
    )

    if resume is None:
        raise HTTPException(status_code=404, detail="Resume not found")

    if resume.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Access denied")

    updated_resume = await update_resume(
        db=db,
        resume=resume,
        title=data.title,
        text=data.text,
        skills=data.skills,
        experience=data.experience,
    )

    return updated_resume


async def delete_resume_use(
    db: AsyncSession,
    resume_id: int,
    current_user: User,
):
    resume = await get_resume_by_id(
        db=db,
        resume_id=resume_id,
    )

    if resume is None:
        raise HTTPException(status_code=404, detail="Resume not found")

    if resume.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Access denied")

    await delete_resume(
        db=db,
        resume=resume,
    )

    return {"detail": "Resume deleted"}