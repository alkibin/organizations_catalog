from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from core.models import OrganizationModel
from core.repositories.base import BaseRepository


class OrganizationRepository(BaseRepository):
    """Репозиторий организации"""

    def __init__(self, session: AsyncSession) -> None:
        super().__init__(model=OrganizationModel, session=session)