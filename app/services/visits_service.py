from datetime import datetime

from sqlalchemy import func, select

from app.database.models.place import Place
from app.database.models.user import User
from app.database.models.visit import Visit
from app.database.session import async_session_maker


# async def add_visit(telegram_id: int, place_id: int) -> bool:
#     async with async_session_maker() as session:
#         user_result = await session.execute(
#             select(User).where(User.telegram_id == telegram_id)
#         )
#         user = user_result.scalar_one_or_none()
#
#         if user is None:
#             return False
#
#         visit_result = await session.execute(
#             select(Visit).where(
#                 Visit.user_id == user.user_id,
#                 Visit.place_id == place_id
#             )
#         )
#         existing_visit = visit_result.scalar_one_or_none()
#
#         if existing_visit is not None:
#             return False
#
#         visit = Visit(
#             user_id=user.user_id,
#             place_id=place_id,
#             visited_at=datetime.utcnow()
#         )
#         session.add(visit)
#         await session.commit()
#         return True

async def add_visit(telegram_id: int, place_id: int) -> bool:
    async with async_session_maker() as session:
        # 1. Найти пользователя
        result = await session.execute(
            select(User).where(User.telegram_id == telegram_id)
        )
        user = result.scalar_one_or_none()

        if user is None:
            return False

        # ВАЖНО: проверяем И user_id, И place_id, без этой проверки появляласьошибка
        result = await session.execute(
            select(Visit).where(
                Visit.place_id == place_id,
                Visit.user_id == user.user_id
            )
        )
        existing_visit = result.scalar_one_or_none()

        if existing_visit:
            return False

        # 3. Добавляем посещение
        visit = Visit(
            user_id=user.user_id,
            place_id=place_id,
            visited_at=datetime.utcnow()
        )

        session.add(visit)
        await session.commit()

        return True


async def get_user_visits(telegram_id: int) -> list[dict]:
    async with async_session_maker() as session:
        user_result = await session.execute(
            select(User).where(User.telegram_id == telegram_id)
        )
        user = user_result.scalar_one_or_none()

        if user is None:
            return []

        result = await session.execute(
            select(Visit, Place)
            .join(Place, Visit.place_id == Place.place_id)
            .where(Visit.user_id == user.user_id)
            .order_by(Visit.visited_at.desc())
        )
        visits_data = []
        for visit, place in result.all():
            visits_data.append(
                {
                    "visit_id": visit.visit_id,
                    "visited_at": visit.visited_at,
                    "place_name": place.name,
                    "place_address": place.address,
                    "place_description": place.description,
                }
            )
        return visits_data


async def get_user_visits_count(telegram_id: int) -> int:
    async with async_session_maker() as session:
        user_result = await session.execute(
            select(User).where(User.telegram_id == telegram_id)
        )
        user = user_result.scalar_one_or_none()

        if user is None:
            return 0

        result = await session.execute(
            select(func.count(Visit.visit_id)).where(Visit.user_id == user.user_id)
        )
        return result.scalar_one()