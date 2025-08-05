from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from core.models import ActivityModel
from core.repositories.base import BaseRepository


class ActivityRepository(BaseRepository):
    """Репозиторий видов деятельности"""

    def __init__(self, session: AsyncSession) -> None:
        super().__init__(model=ActivityModel, session=session)

    async def get_activity_with_children_by_id(self, activity_id: int) -> list[int]:
        root = await self.session.get(self.model, activity_id)
        if not root:
            return []
        return await self._get_activity_with_children_ids(root)

    async def get_activity_with_children_by_name(self, name: str) -> list[int]:
        root = await self.session.execute(select(self.model).where(self.model.name == name))
        if not root:
            return []
        return await self._get_activity_with_children_ids(root)


    async def _get_activity_with_children_ids(self, root: ActivityModel) -> list[int]:
        level1 = await self.session.execute(select(self.model.id).where(self.model.parent_id == root.id))
        level1_ids = list(level1)

        level2 = await self.session.execute(select(self.model.id).where(self.model.parent_id.in_(level1_ids)))
        level2_ids = list(level2)

        level3 = await self.session.execute(select(self.model.id).where(self.model.parent_id.in_(level2_ids)))
        level3_ids = list(level3)

        return [root.id] + level1_ids + level2_ids + level3_ids