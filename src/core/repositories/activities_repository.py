from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.core.models import ActivityModel
from src.core.repositories.base import BaseRepository


class ActivityRepository(BaseRepository):
    """Репозиторий видов деятельности"""

    def __init__(self, session: AsyncSession) -> None:
        super().__init__(model=ActivityModel, session=session)

    async def get_activity_with_children_by_id(self, activity_id: int) -> list[int]:
        "Получает организации по id деятельности"

        root = await self.get_by_id(activity_id)

        if not root:
            return []
        return await self._get_activity_with_children_ids(root)

    async def get_activity_with_children_by_name(self, title: str) -> list[int]:
        "Получает организации по названию деятельности"

        root = await self.get_by_field(title=title)
        if not root:
            return []
        return await self._get_activity_with_children_ids(root[0])


    async def _get_activity_with_children_ids(self, root: ActivityModel) -> list[int]:
        "Получает список связанных организаций с корневой деятельностью до 3 уровня вложенности"

        level1 = await self.session.execute(select(self.model.id).where(self.model.parent_id == root.id))
        level1_ids = [l[0] for l in level1]

        level2 = await self.session.execute(select(self.model.id).where(self.model.parent_id.in_(level1_ids)))
        level2_ids = [l[0] for l in level2]

        level3 = await self.session.execute(select(self.model.id).where(self.model.parent_id.in_(level2_ids)))
        level3_ids = [l[0] for l in level3]

        return [root.id] + level1_ids + level2_ids + level3_ids