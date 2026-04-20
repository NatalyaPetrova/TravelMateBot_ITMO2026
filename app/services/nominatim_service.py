import httpx


BASE_URL = "https://nominatim.openstreetmap.org"

HEADERS = {
    "User-Agent": "TravelMateBot/1.0 (student diploma project)"
}


async def reverse_geocode(lat: float, lon: float) -> str:
    url = f"{BASE_URL}/reverse"

    params = {
        "lat": lat,
        "lon": lon,
        "format": "jsonv2",
        "accept-language": "ru",
    }

    try:
        async with httpx.AsyncClient(headers=HEADERS, timeout=10.0) as client:
            response = await client.get(url, params=params)
            response.raise_for_status()
            data = response.json()

        address = data.get("display_name")
        return address or "Адрес не найден"
    except Exception:
        return "Адрес не найден"