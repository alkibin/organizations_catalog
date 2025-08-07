from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.core.models import OrganizationModel
from src.core.models.association_tables import activities__organizations
from src.core.repositories.base import BaseRepository


class OrganizationRepository(BaseRepository):
    """Репозиторий организации"""

    def __init__(self, session: AsyncSession) -> None:
        super().__init__(model=OrganizationModel, session=session)

    async def get_all_by_activity_ids(self, activities_ids: list[int]):
        "Получить все записи организаций по списку id деятельности"

        query = (
            select(OrganizationModel)  # Импортируйте вашу модель организаций
            .join(
                activities__organizations,
                OrganizationModel.id == activities__organizations.c.organization_id
            )
            .where(activities__organizations.c.activity_id.in_(activities_ids))
            .distinct()
        )

        return await self._execute(query)

    async def get_all_by_building_ids(self, building_ids):
        "Получить все записи организаций по списку id зданий"

        query = (
            select(self.model)
            .where(self.model.building_id.in_(building_ids))
        )
        return await self._execute(query=query)

    async def get_all_by_name(self, title):
        "Получить все записи организаций по совпадению названия"

        query = (
            select(self.model)
            .filter(self.model.title.ilike(f"%{title}%"))
        )
        return await self._execute(query=query)