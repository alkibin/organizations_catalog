from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload
from sqlalchemy import select

from src.core.models import BuildingModel, OrganizationModel
from src.core.repositories.base import BaseRepository


class BuildingRepository(BaseRepository):
    """Репозиторий зданий"""

    def __init__(self, session: AsyncSession) -> None:
        super().__init__(model=BuildingModel, session=session)

    async def get_by_id_with_organizations(self, building_id: int):
        """Получает здание с организациями"""

        return await self.get_by_id(
            building_id,
            options=[selectinload(self.model.organizations).selectinload(OrganizationModel.building)]
        )

    async def get_all_with_attachments(self, **kwargs):
        """Получает все здания с организациями вложенными моделями"""

        return await self.get_all(
            options=[
                selectinload(self.model.organizations).selectinload(OrganizationModel.phones)
            ],
        **kwargs
        )

    async def get_by_locations_box(self, min_lat, min_lon, max_lat, max_lon):
        "Получает здания в заданном радиусе"

        query = (
            select(self.model)
            .where(self.model.lat.between(min_lat, max_lat))
            .where(self.model.lon.between(min_lon, max_lon))
        )
        return await self._execute(query=query)
