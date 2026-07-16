from sqlalchemy.ext.asyncio import AsyncSession
from src.core import db_helper
from src.modules.applications.schemas import ApplicationCreateSchema, ApplicationUpdateSchema, ApplicationReadSchema
from src.modules.auth import User, get_current_user
from src.modules.applications.use_cases import creating_application, getting_application_by_id, getting_all_applications, deleting_application, updating_application
from fastapi import APIRouter, Depends, Response, status

router = APIRouter(
    prefix="/applications",
    tags=["applications"],
)

@router.post("/", status_code=201, response_model=ApplicationReadSchema)
async def create_application(
        application: ApplicationCreateSchema,
        db: AsyncSession = Depends(db_helper.session_getter),
        current_user: User = Depends(get_current_user)
):
    created = await creating_application(
        db=db,
        application_schema=application,
        current_user=current_user
    )
    return created

@router.get("/", status_code=200, response_model=list[ApplicationReadSchema])
async def get_all_applications(
        db: AsyncSession = Depends(db_helper.session_getter),
        current_user: User = Depends(get_current_user)
):
    applications = await getting_all_applications(
        db=db,
        current_user=current_user
    )
    return applications

@router.get("/{app_id}", status_code=200, response_model=ApplicationReadSchema)
async def get_application_id(
        app_id: int,
        db: AsyncSession = Depends(db_helper.session_getter),
        current_user: User = Depends(get_current_user)
):
    application = await getting_application_by_id(
        db=db,
        application_id=app_id,
        current_user=current_user
    )
    return application


@router.put("/{application_id}", status_code=200, response_model=ApplicationReadSchema)
async def putting_application(
        application_id: int,
        application_schema: ApplicationUpdateSchema,
        current_user: User = Depends(get_current_user),
        db: AsyncSession = Depends(db_helper.session_getter),
):
    application = await updating_application(
        db= db,
        application_id=application_id,
        application_schema=application_schema,
        current_user=current_user
    )
    return application

@router.delete("/{application_id}", status_code=204)
async def delete_application(
        application_id: int,
        db: AsyncSession = Depends(db_helper.session_getter),
        current_user: User = Depends(get_current_user)
):
     await  deleting_application(
        db=db,
        application_id=application_id,
        current_user=current_user
    )
     return Response(status_code=status.HTTP_204_NO_CONTENT)