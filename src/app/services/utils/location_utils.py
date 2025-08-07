from geopy.distance import geodesic, Point
from geopy.geocoders import Nominatim
import ssl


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

    geolocator = Nominatim(
        user_agent="my_app_v1.0",
        ssl_context=ssl._create_unverified_context()
    )

    location = geolocator.reverse(query=(lat, lon), language='ru')
    address = location.raw.get("address", {})
    city = address.get("city") or address.get("town") or address.get("village")
    street = address.get("road")

    return city, street


def calculate_bbox(lat: float, lon: float, radius_km: float) -> tuple[float, float, float, float]:
    """
    Рассчитывает bbox (min_lon, min_lat, max_lon, max_lat) вокруг точки с заданным радиусом.
    """
    center = (lat, lon)
    north = geodesic(kilometers=radius_km).destination(center, bearing=0)
    south = geodesic(kilometers=radius_km).destination(center, bearing=180)
    east = geodesic(kilometers=radius_km).destination(center, bearing=90)
    west = geodesic(kilometers=radius_km).destination(center, bearing=270)

    return (west.longitude, south.latitude, east.longitude, north.latitude)