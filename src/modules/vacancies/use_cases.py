from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from src.modules.auth import User
from src.modules.vacancies.models import Vacancy
from src.modules.vacancies.repository import create_vacancy, delete_vacancy, get_user_vacancies, get_vacancy_by_id, update_vacancy
from src.modules.vacancies.schemas import  VacancyCreateSchema, VacancyUpdateSchema


async def creating_vacancy(
    db: AsyncSession,
    current_user: User,
    vacancy_schema: VacancyCreateSchema,
) -> Vacancy:
    created = await create_vacancy(
        db=db,
        vacancy_schema=vacancy_schema,
        user_id=current_user.id,
    )

    return created


async def getting_my_vacancies(
    db: AsyncSession,
    current_user: User,
) -> list[Vacancy]:
    vacancies = await get_user_vacancies(
        db=db,
        user_id=current_user.id,
    )

    return vacancies


async def getting_vacancy_by_id(
    db: AsyncSession,
    id_vacancy: int,
    current_user: User,
) -> Vacancy:
    vacancy = await get_vacancy_by_id(
        db=db,
        id_vacancy=id_vacancy,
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

    return vacancy


async def updating_vacancy(
    db: AsyncSession,
    id_vacancy: int,
    vacancy_schema: VacancyUpdateSchema,
    current_user: User,
) -> Vacancy:
    vacancy = await get_vacancy_by_id(
        db=db,
        id_vacancy=id_vacancy,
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

    updated_vacancy = await update_vacancy(
        db=db,
        vacancy=vacancy,
        title=vacancy_schema.title,
        company=vacancy_schema.company,
        description=vacancy_schema.description,
        requirements=vacancy_schema.requirements,
        location=vacancy_schema.location,
        work_format=vacancy_schema.work_format,
        salary=vacancy_schema.salary,
    )

    return updated_vacancy


async def del_vac(
    db: AsyncSession,
    id_vacancy: int,
    current_user: User,
) -> None:
    vacancy = await get_vacancy_by_id(
        db=db,
        id_vacancy=id_vacancy,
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

    await delete_vacancy(
        db=db,
        id_vacancy=id_vacancy,
    )