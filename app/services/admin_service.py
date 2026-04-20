from sqlalchemy import func, select

from app.database.models.place import Place
from app.database.models.route import Route
from app.database.models.user import User
from app.database.models.visit import Visit
from app.database.session import async_session_maker


async def get_basic_stats() -> dict:
    async with async_session_maker() as session:
        users_count = await session.scalar(select(func.count(User.user_id)))
        places_count = await session.scalar(select(func.count(Place.place_id)))
        routes_count = await session.scalar(select(func.count(Route.route_id)))
        visits_count = await session.scalar(select(func.count(Visit.visit_id)))

        return {
            "users_count": users_count or 0,
            "places_count": places_count or 0,
            "routes_count": routes_count or 0,
            "visits_count": visits_count or 0,
        }