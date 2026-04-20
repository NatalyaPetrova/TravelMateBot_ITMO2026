from app.services.geoapify_service import search_places
from app.utils.distance import calculate_distance


async def get_nearby_places(
    user_lat: float,
    user_lon: float,
    limit: int = 5,
    category: str = "attractions",
) -> tuple[list[dict], str | None]:

    places, error = await search_places(
        lat=user_lat,
        lon=user_lon,
        category=category,
        radius=1500,
    )

    if error:
        return [], error

    result = []

    for place in places:
        distance_km = calculate_distance(
            user_lat,
            user_lon,
            place["lat"],
            place["lon"]
        )

        result.append(
            {
                "place": place,
                "distance_km": round(distance_km, 2),
                "is_external": True,
            }
        )

    result.sort(key=lambda item: item["distance_km"])

    return result[:limit], None