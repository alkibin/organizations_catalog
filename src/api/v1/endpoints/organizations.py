from fastapi import APIRouter
from fastapi import Depends

from src.api.v1.depends import AnnOrganizationService
from src.api.v1.schemas.base_schemas.base import SearchByRadiusSchema
from src.api.v1.schemas.common_schemas import OrganizationBaseResponseSchema
from src.security.static_token import verify_static_token

router = APIRouter(
    prefix='/organizations',
    tags=['organizations'],
    dependencies=[Depends(verify_static_token)]
)


@router.get(
    '/building/{building_id}',
    response_model=list[OrganizationBaseResponseSchema]
)
async def get_organizations_by_building_id(
    building_id: int,
    service: AnnOrganizationService,
):
    "Получить список организации в здании по его айди"

    return await service.get_organizations_by_building_id(building_id)


@router.get(
    '/activity/{activity_id}',
    response_model=list[OrganizationBaseResponseSchema]
)
async def get_organizations_by_activity_id(
    activity_id: int,
    service: AnnOrganizationService
):
    "Получить список организаций по айди вида деятельности"

    return await service.get_organizations_by_activity_id(activity_id)


@router.get(
    '/activity/search/{title}',
    response_model=list[OrganizationBaseResponseSchema]
)
async def get_organizations_by_activity_title(
    service: AnnOrganizationService,
        title: str
):
    "Получить список организаций по названию вида деятельности"

    return await service.get_organizations_by_activity_title(title)


@router.get(
    '/nearby',
    response_model=list[OrganizationBaseResponseSchema]
)
async def get_organizations_nearby(
    service: AnnOrganizationService,
    loc_params: SearchByRadiusSchema = Depends(),

):
    "Получить список организаций в заданном радиусе"

    return await service.organizations_nearby(loc_params)


@router.get(
    '{organization_id}',
    response_model=OrganizationBaseResponseSchema
)
async def get_organization_by_id(
    organization_id: int,
    service: AnnOrganizationService
):
    "Получить описание организации по айди"

    return await service.get_organization_by_id(organization_id)


@router.get(
    '/find/{title}',
    response_model=list[OrganizationBaseResponseSchema]
)
async def get_organizations(
    service: AnnOrganizationService,
    title: str,
):
    "Найти организации по названию"

    return await service.get_organizations_by_name(title)