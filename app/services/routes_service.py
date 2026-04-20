from sqlalchemy import select

from app.database.models.place import Place
from app.database.models.route import Route
from app.database.models.route_point import RoutePoint
from app.database.session import async_session_maker


async def get_routes_by_category(category: str) -> list[dict]:
    async with async_session_maker() as session:
        result = await session.execute(
            select(Route)
            .where(Route.category == category)
            .order_by(Route.title.asc())
        )
        routes = result.scalars().all()

        return [
            {
                "route_id": route.route_id,
                "title": route.title,
                "theme": route.theme,
                "category": route.category,
                "description": route.description,
            }
            for route in routes
        ]


async def get_route_with_points(route_id: int) -> dict | None:
    async with async_session_maker() as session:
        route_result = await session.execute(
            select(Route).where(Route.route_id == route_id)
        )
        route = route_result.scalar_one_or_none()

        if route is None:
            return None

        points_result = await session.execute(
            select(RoutePoint, Place)
            .join(Place, RoutePoint.place_id == Place.place_id)
            .where(RoutePoint.route_id == route_id)
            .order_by(RoutePoint.order_number.asc())
        )

        points = []
        for route_point, place in points_result.all():
            points.append(
                {
                    "order_number": route_point.order_number,
                    "place_name": place.name,
                    "place_address": place.address,
                    "place_description": place.description,
                    "lat": place.lat,
                    "lon": place.lon,
                }
            )

        return {
            "route_id": route.route_id,
            "title": route.title,
            "theme": route.theme,
            "category": route.category,
            "description": route.description,
            "points": points,
        }