from typing import Annotated
from typing import AsyncGenerator

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from core.database import async_session_maker
from core.repositories import ActivityRepository
from core.repositories.base import BaseRepository
from core.repositories import BuildingRepository
from core.repositories import OrganizationRepository



async def get_db() -> AsyncGenerator[AsyncSession, None]:
    """Фабрика сессий"""
    async with async_session_maker() as session:
        try:
            yield session
            await session.commit()
        except Exception as e:
            await session.rollback()
            raise e
        finally:
            await session.close()


def get_repository(repo_type: type[BaseRepository]):
    """Фабрика репозиториев"""

    async def _get_repo(session: AsyncSession = Depends(get_db)):
        return repo_type(session=session)

    return _get_repo


AnnActivitiesRepository = Annotated[ActivityRepository, Depends(get_repository(ActivityRepository))]
AnnBuildingsRepository = Annotated[BuildingRepository, Depends(get_repository(BuildingRepository))]
AnnOrganizationsRepository = Annotated[OrganizationRepository, Depends(get_repository(OrganizationRepository))]
