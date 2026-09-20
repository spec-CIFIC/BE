from typing import Optional

from sqlalchemy.ext.asyncio import AsyncSession

from app.exception.constant.study_plan import StudyPlanErrorCode
from app.exception.exception import CificException
from app.models.orm import User
from app.models.schemas import StudyPlanItem, StudyPlanListResponse
from app.repository.concept import ConceptRepository
from app.repository.study_plan import StudyPlanRepository


class StudyPlanService:
    def __init__(
        self,
        db: AsyncSession,
        study_plan_repo: StudyPlanRepository,
        concept_repo: ConceptRepository,
    ):
        self.db = db
        self.study_plan_repo = study_plan_repo
        self.concept_repo = concept_repo

    async def replace(
        self, user: User, concept_ids: list[int], primary_concept_id: Optional[int] = None
    ) -> StudyPlanListResponse:
        # PUT /study-plan — 주요 개념 목록 전체 교체. 빈 배열이면 전체 해제.
        # primary_concept_id: conceptIds에 포함된 것이어야 함. None이면 반드시 맞힐 영역 해제.
        unique_ids = list(dict.fromkeys(concept_ids))  # 요청 내 중복 제거(순서 유지)
        if unique_ids:
            found = await self.concept_repo.find_by_ids(unique_ids)
            if len(found) != len(unique_ids):
                raise CificException(StudyPlanErrorCode.STUDY_PLAN_CONCEPT_NOT_FOUND)
        if primary_concept_id is not None and primary_concept_id not in unique_ids:
            raise CificException(StudyPlanErrorCode.STUDY_PLAN_PRIMARY_NOT_IN_CONCEPTS)
        await self.study_plan_repo.delete_all(user.id)
        if unique_ids:
            await self.study_plan_repo.create_many(user.id, unique_ids, primary_concept_id)
        await self.db.commit()
        return await self.list(user)

    async def list(self, user: User) -> StudyPlanListResponse:
        # GET /study-plan — 등록된 주요 개념 목록
        plans = await self.study_plan_repo.list_by_user(user.id)
        items = [
            StudyPlanItem(
                conceptId=plan.conceptId,
                conceptName=plan.concept.conceptName,
                isPrimary=plan.isPrimary,
                createdAt=plan.createdAt,
            )
            for plan in plans
        ]
        return StudyPlanListResponse(items=items)
