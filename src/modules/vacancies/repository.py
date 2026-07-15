import datetime

from sqlalchemy import select, delete
from sqlalchemy.ext.asyncio import AsyncSession
from src.modules.vacancies.schemas import VacancyCreateSchema
from .models import Vacancy

async def create_vacancy(
        db: AsyncSession,
        vacancy_schema: VacancyCreateSchema,
        user_id: int
        ):
    vacancy = Vacancy(
        title=vacancy_schema.title,
        company=vacancy_schema.company,
        description=vacancy_schema.description,
        requirements=vacancy_schema.requirements,
        location=vacancy_schema.location,
        work_format=vacancy_schema.work_format,
        salary=vacancy_schema.salary,
        user_id= user_id
    )
    db.add(vacancy)
    await db.commit()
    await db.refresh(vacancy)
    return vacancy

async def get_user_vacancies(
        db: AsyncSession,
        user_id: int
):
    stmt = select(Vacancy).where(Vacancy.user_id == user_id)
    result = await db.execute(stmt)
    return list(result.scalars().all())



async def get_vacancy_by_id(
        db: AsyncSession,
        id_vacancy: int
):
    stmt = select(Vacancy).where(Vacancy.id== id_vacancy)
    result = await db.execute(stmt)
    return result.scalars().first()




async def update_vacancy(
        vacancy: Vacancy,
        db: AsyncSession,
        title: str | None= None,
        company: str | None= None,
        description: str | None= None,
        requirements: str | None= None,
        location: str | None= None,
        work_format: str | None= None,
        salary: int | None= None,
):
    if title is not None:
        vacancy.title = title

    if company is not None:
        vacancy.company = company

    if description is not None:
        vacancy.description = description

    if requirements is not None:
        vacancy.requirements = requirements
    if location is not None:
        vacancy.location = location
    if work_format is not None:
        vacancy.work_format = work_format
    if salary is not None:
        vacancy.salary = salary

    vacancy.updated_at = datetime.datetime.utcnow()

    await db.commit()
    await db.refresh(vacancy)

    return vacancy

async def delete_vacancy(
        db: AsyncSession,
        id_vacancy: int
):
    stmt = delete(Vacancy).where(Vacancy.id== id_vacancy)
    await db.execute(stmt)
    await db.commit()
    return {"status": "success"}