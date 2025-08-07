from datetime import datetime
from typing import TypeVar

from pydantic import BaseModel
from pydantic import ConfigDict
from pydantic import Field

BaseModelSchemaType = TypeVar("BaseModelSchemaType", bound=BaseModel)

class BaseResponseSchema(BaseModel):
    """Базовая схема ответа"""
    
    id: int = Field(
        description="ID объекта"
    )
    created_at: datetime = Field(
        description="Дата создания"
    )
    updated_at: datetime = Field(
        description="Дата обновления"
    )
    is_active: bool = Field(
        default=True, 
        description="Активен ли объект"
    )
    model_config = ConfigDict(from_attributes=True)


class BaseRequestSchema(BaseModel):
    """Базовая схема запроса"""
    pass


class SearchByRadiusSchema(BaseModel):
    """Схема для поиска объектов по радиусу от клиента"""

    lat: float = Field(
        ...,
        ge=-90,
        le=90,
        examples=[55.751244],
        description="Широта"
    )
    lon: float = Field(
        ...,
        ge=-180,
        le=180,
        examples=[37.618423],
        description="Долгота"
    )
    radius: float = Field(
        default=1000,
        ge=0,
        examples=[1000],
        description="Радиус поиска в метрах"
    )