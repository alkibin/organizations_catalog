from typing import TypeVar

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.core.models.base import BaseModel

ModelType = TypeVar("ModelType", bound=BaseModel)


class BaseRepository:
    """Базовый репозиторий"""

    def __init__(self, model: BaseModel, session: AsyncSession) -> None:
        self.model = model
        self.session = session

    async def _execute(
        self, 
        query,
        only_active_objects: bool = True,
        options: list | None = None
    ) -> list[ModelType] | None:
        """
        Базовый метод для выполнения запроса
        """

        actual_query = query

        if only_active_objects and actual_query.is_select:
            actual_query = actual_query.where(self.model.is_active == True)

        if options is not None:
            for option in options:
                actual_query = actual_query.options(option)

        result = await self.session.execute(actual_query)

        if actual_query.is_select:
            return result.scalars().all()
        else:
            return None

    async def get_all(
        self,
        options: list | None = None,
        **kwargs
    ) -> list[ModelType] | None:
        """
        Базовый метод для получения всех объектов с возможностью фильтрации
        """
        
        query = select(self.model).filter_by(**kwargs)
        if options:
            query = query.options(*options)

        model_objects = await self._execute(query=query)

        return model_objects
    
    async def get_all_by_ids(self, ids: list[int]):
        "Базовый метод для получения объектов по списку id"

        query = select(self.model).filter(self.model.id.in_(ids))
        return await self._execute(query)

    async def get_by_id(self, id: int, options: list | None = None) -> ModelType | None:
        """
        Базовый метод для получения объекта по id
        """

        stmt = select(self.model).where(self.model.id == id)

        if options:
            stmt = stmt.options(*options)

        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()


    async def get_by_field(self, **kwargs) -> list[ModelType]:
        """
        Базовый метод для получения списка объектов по параметрам
        """

        query = select(self.model).filter_by(**kwargs)
        results = await self._execute(query=query)
        return results

