from geopy.distance import geodesic, Point
from geopy.geocoders import Nominatim


def is_building_in_radius(
        search_lat: float,
        search_lon: float,
        building_lat: float,
        building_lon: float,
        radius: float
) -> bool:
    "Проверяет находится ли здание в радиусе"

    search_point = Point(search_lat, search_lon)
    building_point = Point(building_lat, building_lon)

    distance = geodesic(search_point, building_point).meters
    return distance <= radius




def get_address_by_coordinates(lat: float, lon: float):
    "Получает адрес по координатам"

    geolocator = Nominatim(user_agent="")

    location = geolocator.reverse((lat, lon), language='ru')
    address = location.raw.get("address", {})
    city = address.get("city") or address.get("town") or address.get("village")
    street = address.get("road")

    return city, street