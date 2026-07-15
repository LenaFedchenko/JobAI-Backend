from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from src.core import db_helper
from src.modules.auth import get_current_user, User
from .shemas import (
    ResumeCreateSchema,
    ResumeUpdateSchema,
    ResumeReadSchema,
)
from src.modules.resumes.use_cases import (
    creating_resume_use,
    get_resumes as get_resumes_use,
    get_resume as get_resume_use,
    update_resume_use,
    delete_resume_use,
)


router = APIRouter(
    prefix="/resumes",
    tags=["Resumes"],
)


@router.post("/", response_model=ResumeReadSchema)
async def create_resume_handler(
    resume: ResumeCreateSchema,
    db: AsyncSession = Depends(db_helper.session_getter),
    current_user: User = Depends(get_current_user),
):
    created_resume = await creating_resume_use(
        db=db,
        resume=resume,
        current_user=current_user,
    )

    return created_resume


@router.get("/", response_model=list[ResumeReadSchema])
async def get_resumes_handler(
    db: AsyncSession = Depends(db_helper.session_getter),
    current_user: User = Depends(get_current_user),
):
    resumes = await get_resumes_use(
        db=db,
        current_user=current_user,
    )

    return resumes


@router.get("/{resume_id}", response_model=ResumeReadSchema)
async def get_resume_handler(
    resume_id: int,
    db: AsyncSession = Depends(db_helper.session_getter),
    current_user: User = Depends(get_current_user),
):
    resume = await get_resume_use(
        db=db,
        resume_id=resume_id,
        current_user=current_user,
    )

    return resume


@router.put("/{resume_id}", response_model=ResumeReadSchema)
async def update_resume_handler(
    resume_id: int,
    resume: ResumeUpdateSchema,
    db: AsyncSession = Depends(db_helper.session_getter),
    current_user: User = Depends(get_current_user),
):
    updated_resume = await update_resume_use(
        db=db,
        resume_id=resume_id,
        data=resume,
        current_user=current_user,
    )

    return updated_resume


@router.delete("/{resume_id}")
async def delete_resume_handler(
    resume_id: int,
    db: AsyncSession = Depends(db_helper.session_getter),
    current_user: User = Depends(get_current_user),
):
    result = await delete_resume_use(
        db=db,
        resume_id=resume_id,
        current_user=current_user,
    )

    return result