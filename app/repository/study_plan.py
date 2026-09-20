from typing import Optional

from sqlalchemy import delete, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.orm import StudyPlan


class StudyPlanRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def list_by_user(self, user_id: int) -> list[StudyPlan]:
        # GET /study-plan, PUT /study-plan — 사용자가 등록한 주요 개념 목록 (concept은 lazy=selectin으로 로드)
        result = await self.db.execute(
            select(StudyPlan)
            .where(StudyPlan.userId == user_id)
            .order_by(StudyPlan.createdAt.asc())
        )
        return list(result.scalars().all())

    async def delete_all(self, user_id: int) -> None:
        # PUT /study-plan — 전체 교체 전 기존 목록 삭제 (커밋은 서비스에서 일괄 처리)
        await self.db.execute(
            delete(StudyPlan).where(StudyPlan.userId == user_id)
        )

    async def create_many(
        self, user_id: int, concept_ids: list[int], primary_concept_id: Optional[int] = None
    ) -> None:
        # PUT /study-plan — 신규 concept 일괄 등록. primary_concept_id와 일치하는 행은 isPrimary=True (커밋은 서비스에서 일괄 처리)
        for concept_id in concept_ids:
            self.db.add(StudyPlan(
                userId=user_id,
                conceptId=concept_id,
                isPrimary=(concept_id == primary_concept_id),
            ))
