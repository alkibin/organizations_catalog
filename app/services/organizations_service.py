from app.services.base import BaseService
from core.depends import AnnOrganizationsRepository, AnnActivitiesRepository, AnnBuildingsRepository
from core.models import OrganizationModel
from app.services.utils.location_utils import is_building_in_radius, get_address_by_coordinates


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

        building = await self.buildings_repository.get_by_id(building_id)
        if building:
            return building.organizations
        return []

    async def get_organizations_by_activity_id(self, activity_id: int):
        "Получает организации по id деятельности"

        activity_ids = await self.activities_repository.get_activity_with_children_by_name(activity_id)
        organizations = await self.organizations_repository.get_all_by_ids(activity_ids)
        return organizations

    async def get_buildings_with_organizations_nearby(self, lat: float, lon: float, radius: int):
        "Получает здания в заданном радиусе"

        city, street =get_address_by_coordinates(lat, lon)
        buildings =await self.buildings_repository.get_all(city=city, street=street)
        nearby_buildings = []
        for building in buildings:
            if is_building_in_radius(lat, lon, building.lat, building.lon, radius):
                nearby_buildings.append(building)

        return nearby_buildings

    async def get_organizations_by_activity_name(self, params):
        activity_ids = await self.activities_repository.get_activity_with_children_by_name(params.name)
        organizations = await self.organizations_repository.get_all_by_ids(activity_ids)
        return organizations

    async def get_organization_by_id(self, organization_id: int):
        organization = await self.organizations_repository.get_by_id(organization_id)
        return organization

    async def get_organizations(self, organization: OrganizationModel):
        return await self.organizations_repository.get_all(organization)