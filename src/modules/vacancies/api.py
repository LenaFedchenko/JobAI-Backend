from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from starlette import status

from src.core import db_helper
from src.modules.auth import User, get_current_user
from src.modules.vacancies.schemas import VacancyCreateSchema, VacancyUpdateSchema, VacancyReadSchema
from src.modules.vacancies.use_cases import creating_vacancy, getting_my_vacancies, updating_vacancy, del_vac, getting_vacancy_by_id

router = APIRouter(
    prefix="/vacancies",
    tags=["vacancies"],
)

@router.post("", response_model=VacancyReadSchema,)
async def create_vacancy(
    vacancy_schema: VacancyCreateSchema,
    db: AsyncSession = Depends(db_helper.session_getter),
    current_user: User = Depends(get_current_user),
):
    created = await creating_vacancy(
        db=db,
        current_user=current_user,
        vacancy_schema=vacancy_schema,
    )
    return created

@router.get("", response_model=list[VacancyReadSchema])
async def get_vacancies(db: AsyncSession = Depends(db_helper.session_getter), current_user: User = Depends(get_current_user)):
    all_vacancies = await getting_my_vacancies(
        db=db,
        current_user=current_user
    )
    return all_vacancies

@router.get("/{id_vac}", response_model=VacancyReadSchema)
async def getting_by_id_vac(id_vac: int, db: AsyncSession = Depends(db_helper.session_getter), current_user: User = Depends(get_current_user)):
    vacancy = await getting_vacancy_by_id(
        db=db,
        id_vacancy=id_vac,
        current_user=current_user,
    )
    return vacancy

@router.put("/{id_vac}", response_model=VacancyReadSchema)
async def putting_by_id_vac(id_vac: int, vacancy_schema: VacancyUpdateSchema, db: AsyncSession = Depends(db_helper.session_getter), current_user: User = Depends(get_current_user)):
    vacancy = await updating_vacancy(
        db=db,
        id_vacancy= id_vac,
        vacancy_schema=vacancy_schema,
        current_user=current_user
    )
    return vacancy

@router.delete("/{id_vac}", status_code=status.HTTP_204_NO_CONTENT)
async def del_vacan(id_vac: int, db: AsyncSession = Depends(db_helper.session_getter), current_user: User = Depends(get_current_user)):
    await del_vac(
        db=db,
        id_vacancy= id_vac,
        current_user=current_user
    )