from fastapi import APIRouter, Depends

from app.api.deps import get_current_user, get_study_plan_service
from app.models.orm import User
from app.models.schemas import StudyPlanReplaceRequest, StudyPlanListResponse
from app.services.v1.study_plan import StudyPlanService

router = APIRouter(prefix="/study-plan", tags=["study-plan"])


@router.get("", response_model=StudyPlanListResponse)
async def list_study_plan(
    current_user: User = Depends(get_current_user),
    study_plan_service: StudyPlanService = Depends(get_study_plan_service),
):
    return await study_plan_service.list(current_user)


@router.put("", response_model=StudyPlanListResponse)
async def replace_study_plan(
    body: StudyPlanReplaceRequest,
    current_user: User = Depends(get_current_user),
    study_plan_service: StudyPlanService = Depends(get_study_plan_service),
):
    return await study_plan_service.replace(current_user, body.conceptIds, body.primaryConceptId)
