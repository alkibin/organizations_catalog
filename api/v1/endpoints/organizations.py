from fastapi import APIRouter
from fastapi import Depends
from fastapi import Request
from api.v1.depends import AnnOrganizationService

router = APIRouter(prefix='/organizations', tags=['organizations'])


@router.get('/building/{building_id}')
async def get_organizations_by_building_id(
    request: Request,
    building_id: int,
    service: AnnOrganizationService,
    pagination: PaginationParamsSchema = Depends()
):
    await service.get_organizations_by_building_id(building_id)


@router.get('/activity')
async def get_organizations_by_activity_name(
    request: Request,
    activity_id: int,
    service: AnnOrganizationService,
    query_params: OrganizationQueryParamsSchema = Depends(),
    pagination: PaginationParamsSchema = Depends()

):
    await service.get_organizations_by_activity_name(query_params)


@router.get('/activity/{activity_id}')
async def get_organizations_by_activity_id(
    request: Request,
    activity_id: int,
    service: AnnOrganizationService,
    pagination: PaginationParamsSchema = Depends(),

):
    await service.get_organizations_by_activity_id(activity_id)


@router.get('/nearby/lat={lat}&lon={lon}&radius={radius}')
async def get_organizations_nearby(
    request: Request,
    lat: float,
    lon: float,
    radius: int,
    service: AnnOrganizationService
):
    await service.get_buildings_with_organizations_nearby(lat, lon, radius)


@router.get('{organization_id}')
async def get_organization_by_id(
    request: Request,
    organization_id: int,
    service: AnnOrganizationService
):
    await service.get_organization_by_id(organization_id)


@router.get('/')
async def get_organizations(
    request: Request,
    service: AnnOrganizationService,
    pagination: PaginationParamsSchema = Depends(),
    query_params: OrganizationQueryParamsSchema = Depends(),

):
    await service.get_organizations_by_name()