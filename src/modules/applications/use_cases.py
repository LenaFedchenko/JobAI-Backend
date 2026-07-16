from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from src.modules.applications import Application
from src.modules.applications.repository import create_application, get_user_applications, get_application_by_id, update_application, delete_application
from src.modules.applications.schemas import ApplicationCreateSchema, ApplicationUpdateSchema
from src.modules.auth import User
from src.modules.resumes.repository import get_resume_by_id
from src.modules.vacancies.repository import get_vacancy_by_id


async def creating_application(
        db: AsyncSession,
        application_schema: ApplicationCreateSchema,
        current_user: User
) -> Application:
    resume = await get_resume_by_id(
        db,
        application_schema.resume_id,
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
        application_schema.vacancy_id,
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
    application = await create_application(
        db=db,
        application_schema=application_schema,
        user_id=current_user.id
    )
    return application

async def getting_all_applications(
        db: AsyncSession,
        current_user: User
):
    applications = await get_user_applications(db= db, user_id= current_user.id)
    return applications

async def getting_application_by_id(
        db: AsyncSession,
        application_id: int,
        current_user: User
):
    application = await get_application_by_id(
        db=db,
        id_application=application_id,
    )
    if application is None:
        raise HTTPException(
            status_code=404,
            detail="Application not found",
        )

    if application.user_id != current_user.id:
        raise HTTPException(
            status_code=403,
            detail="Access denied",
        )
    return application

async def deleting_application(
    db: AsyncSession,
    application_id: int,
    current_user: User,
) -> None:
    application = await get_application_by_id(
        db=db,
        id_application=application_id,
    )

    if application is None:
        raise HTTPException(
            status_code=404,
            detail="Application not found",
        )

    if application.user_id != current_user.id:
        raise HTTPException(
            status_code=403,
            detail="Access denied",
        )

    await delete_application(
        db=db,
        id_application=application_id,
    )

async def updating_application(
    db: AsyncSession,
    application_id: int,
    application_schema: ApplicationUpdateSchema,
    current_user: User,
) -> Application:
    application = await get_application_by_id(
        db=db,
        id_application=application_id,
    )

    if application is None:
        raise HTTPException(
            status_code=404,
            detail="Application not found",
        )

    if application.user_id != current_user.id:
        raise HTTPException(
            status_code=403,
            detail="Access denied",
        )

    updated_application = await update_application(
        application=application,
        db=db,
        notes=application_schema.notes,
        status=application_schema.status,
    )

    return updated_application