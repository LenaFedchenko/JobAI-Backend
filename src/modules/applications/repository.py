import datetime

from sqlalchemy import select, delete
from sqlalchemy.ext.asyncio import AsyncSession

from src.modules.applications import Application
from src.modules.applications.schemas import ApplicationCreateSchema


async def create_application(
        db: AsyncSession,
        application_schema: ApplicationCreateSchema,
        user_id: int
        ):
    applic = Application(
        notes=application_schema.notes,
        status=application_schema.status,
        resume_id=application_schema.resume_id,
        vacancy_id=application_schema.vacancy_id,
        user_id= user_id
    )
    db.add(applic)
    await db.commit()
    await db.refresh(applic)
    return applic

async def get_user_applications(
        db: AsyncSession,
        user_id: int
):
    stmt = select(Application).where(Application.user_id == user_id)
    result = await db.execute(stmt)
    return list(result.scalars().all())

async def get_application_by_id(
        db: AsyncSession,
        id_application: int
):
    stmt = select(Application).where(Application.id== id_application)
    result = await db.execute(stmt)
    return result.scalars().first()

async def update_application(
        application: Application,
        db: AsyncSession,
        notes: str | None= None,
        status: str | None = None,
):
    if notes is not None:
        application.notes = notes

    if status is not None:
        application.status = status

    application.updated_at = datetime.datetime.utcnow()

    await db.commit()
    await db.refresh(application)

    return application

async def delete_application(
        db: AsyncSession,
        id_application: int
):
    stmt = delete(Application).where(Application.id== id_application)
    await db.execute(stmt)
    await db.commit()
    return {"status": "success"}