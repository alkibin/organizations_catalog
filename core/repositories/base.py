from typing import TypeVar

# from sqlalchemy.dialects import postgresql
from core.constants import DefaultPaginationConsts
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from core.models.base import BaseModel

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

        :param query: Запрос
        :type query: Query
        :param only_active_objects: Параметр для фильтрации активных объектов
        :type only_active_objects: bool
        :param options: Опции для запроса (жадная загрузка)
        :type options: list
        :returns: Список объектов или [] если выборка, и None если изменение
        :rtype: list[ModelType] | None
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
        offset: int = DefaultPaginationConsts.OFFSET,
        limit: int = DefaultPaginationConsts.LIMIT,
        options: list = None,
        **kwargs
    ) -> list[ModelType] | None:
        """
        Базовый метод для получения всех объектов
        с возможностью фильтрации
        
        :param offset: Смещение
        :type offset: int
        :param limit: Лимит
        :type limit: int
        :type options: list
        :param kwargs: Параметры фильтрации
        :returns: Список объектов или None, если список пуст
        :rtype: list[ModelType] | None
        """        
        
        dt_start = kwargs.pop('dt_start', None)
        dt_end = kwargs.pop('dt_end', None)
        
        query = select(self.model).offset(offset).limit(limit).filter_by(**kwargs)

        if dt_start and dt_end:
            query = query.filter(self.model.created_at.between(dt_start, dt_end))
        
        if options:
            query = query.options(options)
        

        model_objects = await self._execute(query=query)

        return model_objects
    
    async def get_all_by_ids(self, ids: list[int]):
        "Базовый метод для получения объектов по списку id"

        query = select(self.model).filter(self.model.id.in_(ids), self.model.is_active == True)
        return await self._execute(query)

    async def get_by_id(self, id: int, options: list | None = None) -> ModelType | None:
        """
        Базовый метод для получения объекта по id

        :param id: ID объекта
        :type id: int
        :returns: Объект, если найден, иначе None
        :rtype: ModelType
        :options: list of options f.e. selectinload or etc
        """

        stmt = select(self.model).where(self.model.id == id)

        if options:
            stmt = stmt.options(*options)

        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()

    async def get_one_or_none(self, **kwargs) -> ModelType | None:
        """
        Базовый метод для получения одного объекта по параметрам

        :param kwargs: Параметры
        :returns: Объект, если найден, иначе None
        :rtype: ModelType | None
        """

        query = select(self.model).filter_by(**kwargs)
        results = await self._execute(query=query)
        if not results:
            return None
        return results[0]

    async def is_exist(
        self, 
        id: int,
    ) -> bool:
        """
        Базовый метод репозитория для проверки 
        существования объекта по id
        
        :param id: ID объекта
        :type id: int
        :returns: True, если объект существует, иначе False
        :rtype: bool
        """

        query = select(self.model).where(self.model.id == id)
        result = await self._execute(query=query)
        return bool(result)

    async def get_by_field(self, **kwargs) -> list[ModelType]:
        """
        Базовый метод для получения списка объектов по параметрам

        :param kwargs: Параметры
        :returns: Список объектов
        :rtype: list[ModelType]
        """

        query = select(self.model).filter_by(**kwargs)
        results = await self._execute(query=query)
        return results

