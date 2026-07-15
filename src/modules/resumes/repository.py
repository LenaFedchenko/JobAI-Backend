from datetime import datetime

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.modules.resumes import Resume


async def create_resume(
    db: AsyncSession,
    user_id: int,
    title: str,
    text: str,
    skills: str,
    experience: str,
) -> Resume:
    resume = Resume(
        user_id=user_id,
        title=title,
        text=text,
        skills=skills,
        experience=experience,
        created_at=datetime.utcnow(),
        updated_at=datetime.utcnow(),
    )

    db.add(resume)
    await db.commit()
    await db.refresh(resume)

    return resume


async def get_user_resumes(
    db: AsyncSession,
    user_id: int,
) -> list[Resume]:
    stmt = select(Resume).where(Resume.user_id == user_id)

    result = await db.execute(stmt)

    return list(result.scalars().all())


async def get_resume_by_id(
    db: AsyncSession,
    resume_id: int,
) -> Resume | None:
    stmt = select(Resume).where(Resume.id == resume_id)

    result = await db.execute(stmt)

    return result.scalar_one_or_none()


async def update_resume(
    db: AsyncSession,
    resume: Resume,
    title: str | None = None,
    text: str | None = None,
    skills: str | None = None,
    experience: str | None = None,
) -> Resume:
    if title is not None:
        resume.title = title

    if text is not None:
        resume.text = text

    if skills is not None:
        resume.skills = skills

    if experience is not None:
        resume.experience = experience

    resume.updated_at = datetime.utcnow()

    await db.commit()
    await db.refresh(resume)

    return resume


async def delete_resume(
    db: AsyncSession,
    resume: Resume,
) -> None:
    await db.delete(resume)
    await db.commit()