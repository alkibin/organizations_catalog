from datetime import datetime
from typing import Literal
from typing import TypeVar

from pydantic import BaseModel
from pydantic import ConfigDict
from pydantic import Field
from pydantic import HttpUrl
from pydantic import model_validator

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


class BaseFiltersSchema(BaseModel):
    """Базовая схема фильтров"""
    
    dt_start: datetime | None = Field(
        default=None,
        description="Дата начала периода фильтрации"
    )
    dt_end: datetime | None = Field(
        default=None,
        description="Дата окончания периода фильтрации"
    )


class PaginationParamsSchema(BaseModel):
    limit: int | None = 100
    offset: int | None = 0

