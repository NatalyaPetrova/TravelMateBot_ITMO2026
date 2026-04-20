import httpx


OVERPASS_URLS = [
    "https://overpass-api.de/api/interpreter",
    "https://overpass.private.coffee/api/interpreter",
]

HEADERS = {
    "User-Agent": "TravelMateBot/1.0 (student diploma project)"
}


CATEGORY_QUERIES = {
    "attractions": [
        '"tourism"="attraction"',
        '"historic"',
    ],
    "museums": [
        '"tourism"="museum"',
    ],
    "cafes": [
        '"amenity"="cafe"',
        '"amenity"="restaurant"',
    ],
}


async def search_nearby_places(
    lat: float,
    lon: float,
    radius: int = 1200,
    category: str = "attractions",
) -> tuple[list[dict], str | None]:
    selectors = CATEGORY_QUERIES.get(category, CATEGORY_QUERIES["attractions"])

    body_parts = []
    for selector in selectors:
        body_parts.extend([
            f"node[{selector}](around:{radius},{lat},{lon});",
            f"way[{selector}](around:{radius},{lat},{lon});",
        ])

    overpass_query = f"""
    [out:json][timeout:12];
    (
      {' '.join(body_parts)}
    );
    out center tags;
    """

    last_error = "Неизвестная ошибка"

    for url in OVERPASS_URLS:
        try:
            async with httpx.AsyncClient(timeout=18.0, headers=HEADERS) as client:
                response = await client.post(
                    url,
                    content=overpass_query.encode("utf-8")
                )
                response.raise_for_status()
                data = response.json()
                break
        except Exception as e:
            last_error = str(e)
            continue
    else:
        return [], f"Все Overpass-серверы недоступны: {last_error}"

    results = []
    for element in data.get("elements", []):
        tags = element.get("tags", {})

        name = tags.get("name")
        if not name:
            continue

        lat_value = element.get("lat")
        lon_value = element.get("lon")

        if lat_value is None or lon_value is None:
            center = element.get("center", {})
            lat_value = center.get("lat")
            lon_value = center.get("lon")

        if lat_value is None or lon_value is None:
            continue

        description = (
            tags.get("description")
            or tags.get("tourism")
            or tags.get("historic")
            or tags.get("amenity")
            or "Описание отсутствует"
        )

        results.append(
            {
                "osm_type": element.get("type"),
                "osm_id": element.get("id"),
                "name": name,
                "description": description,
                "address": tags.get("addr:full") or "Адрес не указан",
                "street": tags.get("addr:street"),
                "house_number": tags.get("addr:housenumber"),
                "city": tags.get("addr:city"),
                "lat": lat_value,
                "lon": lon_value,
                "source": "osm_overpass",
            }
        )

    unique = []
    seen = set()
    for item in results:
        key = (item["name"], round(item["lat"], 5), round(item["lon"], 5))
        if key not in seen:
            seen.add(key)
            unique.append(item)

    return unique, None