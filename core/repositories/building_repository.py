from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from core.models import BuildingModel
from core.repositories.base import BaseRepository


class BuildingRepository(BaseRepository):
    """Репозиторий зданий"""

    def __init__(self, session: AsyncSession) -> None:
        super().__init__(model=BuildingModel, session=session)
