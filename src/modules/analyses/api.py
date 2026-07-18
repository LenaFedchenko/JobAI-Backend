from fastapi import APIRouter
from fastapi.params import Depends
from src.core import db_helper
from src.modules.analyses.schemas import AnalysisReadSchema
from src.modules.analyses.use_cases import *
from src.modules.auth import get_current_user

router = APIRouter(
    prefix="/analyses",
    tags=["analyses"],
)

@router.post("", status_code=201, response_model=AnalysisReadSchema)
async def starting_analysis(
        analysis_schema: AnalysisCreateSchema,
        db: AsyncSession = Depends(db_helper.session_getter),
        current_user: User = Depends(get_current_user)
):
    started = await start_analysis(
        db=db,
        analysis_schema=analysis_schema,
        current_user= current_user
    )
    return started

@router.get("", status_code=200, response_model=list[AnalysisReadSchema])
async def get_analysis(
        db: AsyncSession = Depends(db_helper.session_getter),
        current_user: User = Depends(get_current_user),
):
    analysis = await get_all_analyses(
        db=db,
        current_user= current_user
    )
    return analysis


@router.get("/{id_analysis}", status_code=200, response_model=AnalysisReadSchema)
async def get_by_id(
        id_analysis:int,
        db: AsyncSession = Depends(db_helper.session_getter),
        current_user: User = Depends(get_current_user)
):
    analys = await getting_analysis_by_id(
        db=db,
        analysis_id=id_analysis,
        current_user= current_user
    )
    return analys


@router.delete("/{id_analysis}", status_code=204)
async def delete_by_id(
        id_analysis:int,
        db: AsyncSession = Depends(db_helper.session_getter),
        current_user: User = Depends(get_current_user)
):
    await del_analysis(
        db=db,
        analysis_id=id_analysis,
        current_user= current_user
    )