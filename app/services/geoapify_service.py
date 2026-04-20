import httpx

from app.config import settings


BASE_URL = "https://api.geoapify.com/v2/places"

CATEGORY_MAP = {
    "attractions": "tourism.attraction,heritage",
    "museums": "entertainment.museum",
    "cafes": "catering.cafe,catering.restaurant",
}


def build_clean_address(props: dict) -> str:
    street = props.get("street")
    house = props.get("housenumber")
    city = props.get("city")

    parts = []

    if street and house:
        parts.append(f"{street}, {house}")
    elif street:
        parts.append(street)

    if city:
        parts.append(city)

    if parts:
        return ", ".join(parts)

    return props.get("formatted") or "Адрес не указан"


async def search_places(
    lat: float,
    lon: float,
    category: str = "attractions",
    radius: int = 1000,
) -> tuple[list[dict], str | None]:
    categories = CATEGORY_MAP.get(category, CATEGORY_MAP["attractions"])

    params = {
        "categories": categories,
        "filter": f"circle:{lon},{lat},{radius}",
        "bias": f"proximity:{lon},{lat}",
        "limit": 10,
        "lang": "ru",
        "apiKey": settings.geoapify_api_key,
    }

    try:
        async with httpx.AsyncClient(timeout=10.0) as client:
            response = await client.get(BASE_URL, params=params)
            response.raise_for_status()
            data = response.json()
    except Exception as e:
        return [], f"Ошибка Geoapify: {e}"

    results = []

    for feature in data.get("features", []):
        props = feature.get("properties", {})

        name = props.get("name")
        if not name:
            continue

        lat_value = props.get("lat")
        lon_value = props.get("lon")

        if lat_value is None or lon_value is None:
            continue

        results.append(
            {
                "name": name,
                "address": build_clean_address(props),
                "lat": lat_value,
                "lon": lon_value,
            }
        )

    return results, None