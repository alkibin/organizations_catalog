from src.app.services.base import BaseService
from src.core.depends import AnnOrganizationsRepository, AnnActivitiesRepository, AnnBuildingsRepository
from src.core.models import OrganizationModel
from src.app.services.utils.location_utils import is_building_in_radius, get_address_by_coordinates, calculate_bbox
from src.app.services.exceptions.base import BaseServiceException


class OrganizationService(BaseService):
    def __init__(
        self,
        organizations_repository: AnnOrganizationsRepository,
        activities_repository: AnnActivitiesRepository,
        buildings_repository: AnnBuildingsRepository

    ) -> None:
        self.organizations_repository = organizations_repository
        self.activities_repository = activities_repository
        self.buildings_repository = buildings_repository

        super().__init__()

    async def get_organizations_by_building_id(self, building_id: int):
        "Получает организации по id здания"

        building = await self.buildings_repository.get_by_id_with_organizations(building_id)
        if not building:
            raise BaseServiceException('Building not found')

        return building.organizations

    async def get_organizations_by_activity_id(self, activity_id: int):
        "Получает организации по id деятельности"

        activity_ids = await self.activities_repository.get_activity_with_children_by_id(activity_id)

        if not activity_ids:
            raise BaseServiceException('Activities not found')
        organizations = await self.organizations_repository.get_all_by_activity_ids(activity_ids)

        return organizations

    async def get_buildings_nearby_using_api(self,loc_params) -> list[int]:
        "Получает здания в заданном радиусе через апи геопай"

        try:
        # Получаем адрес по координатам из апи
            city, street = get_address_by_coordinates(loc_params.lat, loc_params.lon)

        except Exception as e:
            raise BaseServiceException('Cannot get address by coordinates')

        # Если радиус меньше 10 метров, то ищем ближайшие здания на улице
        if loc_params.radius < 10:
            buildings = await self.buildings_repository.get_all_with_attachments(city=city, street=street)
        else:
            # Если радиус больше 10 метров, то ищем здания в городе
            buildings = await self.buildings_repository.get_all_with_attachments(city=city)

        nearby_buildings = []
        for building in buildings:
            if is_building_in_radius(loc_params.lat, loc_params.lon, building.lat, building.lon, loc_params.radius):
                nearby_buildings.append(building)

        return [b.id for b in nearby_buildings] if nearby_buildings else []

    async def get_buildings_nearby_using_bbox(self, loc_params) -> list[int]:
        "Получает здания в заданном радиусе используя bbox"

        min_lon, min_lat, max_lon, max_lat = calculate_bbox(loc_params.lat, loc_params.lon, loc_params.radius)
        buildings = await self.buildings_repository.get_by_locations_box(min_lat, min_lon, max_lat, max_lon)

        return [b.id for b in buildings]

    async def organizations_nearby(self, loc_params):
        "Получает организации в заданном радиусе"

        nearby_buildings = await self.get_buildings_nearby_using_bbox(loc_params)
        if not nearby_buildings:
            raise BaseServiceException('Buildings not found')

        return await self.organizations_repository.get_all_by_building_ids(nearby_buildings)

    async def get_organizations_by_activity_title(self, title):
        "Получает организации по названию деятельности"

        activity_ids = await self.activities_repository.get_activity_with_children_by_name(title)

        if not activity_ids:
            raise BaseServiceException('Activities not found')
        return await self.organizations_repository.get_all_by_activity_ids(activity_ids)

    async def get_organization_by_id(self, organization_id: int):
        "Получает организацию по id"

        organization = await self.organizations_repository.get_by_id(organization_id)
        if not organization:
            raise BaseServiceException('Organization not found')

        return organization

    async def get_organizations_by_name(self, title):
        "Получает организации по названию"

        organizations = await self.organizations_repository.get_all_by_name(title)
        if not organizations:
            raise BaseServiceException('Organization not found')

        return organizations