from sqlalchemy import select

from app.database.models.place import Place
from app.database.session import async_session_maker


async def create_or_get_external_place(
    external_id: str,
    name: str,
    address: str,
    lat: float,
    lon: float,
) -> Place:
    async with async_session_maker() as session:
        result = await session.execute(
            select(Place).where(Place.external_id == external_id)
        )
        place = result.scalar_one_or_none()

        if place is not None:
            return place

        place = Place(
            external_id=external_id,
            name=name,
            description=None,
            address=address,
            lat=lat,
            lon=lon,
            category_id=None,
            source="geoapify",
        )
        session.add(place)
        await session.commit()
        await session.refresh(place)
        return place