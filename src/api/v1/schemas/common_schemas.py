from pydantic import Field, BaseModel, model_validator
from src.api.v1.schemas.base_schemas.base import BaseResponseSchema


class BaseActivityResponseSchema(BaseResponseSchema):
    "Схема ответа видов деятельности"

    title: str = Field(
        description="Название деятельности"
    )


class PhoneModelSchema(BaseModel):
    "Схема ответа телефонов"

    phone: str


class BuildingBaseResponseSchema(BaseResponseSchema):
    "Схема ответа для зданий"
    address: str
    location: dict[str, float]

    @model_validator(mode='before')
    def prepare_response_data(cls, data):
        country = data.country
        city = data.city
        street = data.street
        house = data.house
        lat = data.lat
        lon = data.lon
        result = {
            'address': f"{country}, {city}, {street}, {house}",
            'location': {'lat': lat, 'lon': lon}
        }
        result.update(data.__dict__)

        return result


class OrganizationBaseResponseSchema(BaseResponseSchema):
    "Схема ответа для организаций"

    title: str = Field(
        description="Название организации"
    )
    activities: list[BaseActivityResponseSchema]
    phones: list[PhoneModelSchema]
    building: BuildingBaseResponseSchema
