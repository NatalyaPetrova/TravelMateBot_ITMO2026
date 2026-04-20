# from sqlalchemy import func, select
#
# from app.database.models.place import Place
# from app.database.models.user import User
# from app.database.models.visit import Visit
# from app.database.session import async_session_maker
#
#
# async def get_user_recommendations(telegram_id: int, limit: int = 5) -> list[Place]:
#     async with async_session_maker() as session:
#         user_result = await session.execute(
#             select(User).where(User.telegram_id == telegram_id)
#         )
#         user = user_result.scalar_one_or_none()
#
#         if user is None:
#             return []
#
#         visited_places_result = await session.execute(
#             select(Visit.place_id).where(Visit.user_id == user.user_id)
#         )
#         visited_place_ids = [row[0] for row in visited_places_result.all()]
#
#         # Находим любимые категории пользователя по истории посещений
#         favorite_categories_result = await session.execute(
#             select(Place.category_id, func.count(Visit.visit_id).label("visits_count"))
#             .join(Visit, Visit.place_id == Place.place_id)
#             .where(Visit.user_id == user.user_id)
#             .group_by(Place.category_id)
#             .order_by(func.count(Visit.visit_id).desc())
#         )
#         favorite_categories = [row[0] for row in favorite_categories_result.all() if row[0] is not None]
#
#         # Если история есть — рекомендуем по любимым категориям
#         if favorite_categories:
#             stmt = (
#                 select(Place)
#                 .where(Place.category_id.in_(favorite_categories))
#                 .order_by(Place.place_id.asc())
#             )
#
#             if visited_place_ids:
#                 stmt = stmt.where(~Place.place_id.in_(visited_place_ids))
#
#             result = await session.execute(stmt.limit(limit))
#             return list(result.scalars().all())
#
#         # Если истории нет — просто отдаем базовые места
#         stmt = select(Place).order_by(Place.place_id.asc()).limit(limit)
#         result = await session.execute(stmt)
#         return list(result.scalars().all())



from sqlalchemy import func, select

from app.database.models.category import Category
from app.database.models.place import Place
from app.database.models.user import User
from app.database.models.visit import Visit
from app.database.session import async_session_maker


async def get_user_recommendations(telegram_id: int, limit: int = 5) -> list[Place]:
    async with async_session_maker() as session:
        # 1. Пользователь
        user_result = await session.execute(
            select(User).where(User.telegram_id == telegram_id)
        )
        user = user_result.scalar_one_or_none()
        if user is None:
            return await get_start_recommendations(session, limit)

        # 2. Посещённые места
        visited_result = await session.execute(
            select(Visit.place_id).where(Visit.user_id == user.user_id)
        )
        visited_place_ids = [row[0] for row in visited_result.all()]

        # 3. Если истории нет - стартовая подборка
        if not visited_place_ids:
            return await get_start_recommendations(session, limit)

        # 4. Любимые категории
        favorite_categories_result = await session.execute(
            select(Place.category_id, func.count(Visit.visit_id).label("visits_count"))
            .join(Visit, Visit.place_id == Place.place_id)
            .where(Visit.user_id == user.user_id)
            .group_by(Place.category_id)
            .order_by(func.count(Visit.visit_id).desc())
        )

        favorite_category_ids = [
            row[0]
            for row in favorite_categories_result.all()
            if row[0] is not None
        ]

        if not favorite_category_ids:
            return await get_start_recommendations(session, limit)

        recommendations: list[Place] = []
        used_place_ids = set(visited_place_ids)

        # 5. Берём по 2 места из двух самых частых категорий
        for category_id in favorite_category_ids[:2]:
            result = await session.execute(
                select(Place)
                .where(Place.category_id == category_id)
                .where(~Place.place_id.in_(used_place_ids))
                .limit(2)
            )
            places = list(result.scalars().all())

            for place in places:
                if place.place_id not in used_place_ids:
                    recommendations.append(place)
                    used_place_ids.add(place.place_id)

            if len(recommendations) >= limit:
                return recommendations[:limit]

        # 6. Добираем любыми ещё не посещёнными местами
        result = await session.execute(
            select(Place)
            .where(~Place.place_id.in_(used_place_ids))
            .limit(limit - len(recommendations))
        )
        extra_places = list(result.scalars().all())

        for place in extra_places:
            if place.place_id not in used_place_ids:
                recommendations.append(place)
                used_place_ids.add(place.place_id)

        return recommendations[:limit]


async def get_start_recommendations(session, limit: int = 5) -> list[Place]:
    categories_result = await session.execute(select(Category))
    categories = categories_result.scalars().all()
    category_map = {category.name: category.category_id for category in categories}

    recommendations: list[Place] = []
    used_place_ids = set()

    plan = [
        ("Достопримечательности", 2),
        ("Музеи", 2),
        ("Кафе", 1),
    ]

    for category_name, count in plan:
        category_id = category_map.get(category_name)
        if not category_id:
            continue

        result = await session.execute(
            select(Place)
            .where(Place.category_id == category_id)
            .limit(count)
        )
        places = list(result.scalars().all())

        for place in places:
            if place.place_id not in used_place_ids:
                recommendations.append(place)
                used_place_ids.add(place.place_id)

    # Если вдруг не набрали 5, добираем любыми местами
    if len(recommendations) < limit:
        result = await session.execute(
            select(Place).limit(limit * 2)
        )
        extra_places = list(result.scalars().all())

        for place in extra_places:
            if place.place_id not in used_place_ids:
                recommendations.append(place)
                used_place_ids.add(place.place_id)

            if len(recommendations) >= limit:
                break

    return recommendations[:limit]