import asyncio



from app.bot import bot, dp
from app.database.base import Base
from app.database.models.category import Category
from app.database.models.place import Place
from app.database.models.user import User
from app.database.models.visit import Visit
from app.database.session import engine
from app.database.models.route import Route
from app.database.models.route_point import RoutePoint
from app.handlers.help import router as help_router
from app.handlers.menu import router as menu_router
from app.handlers.nearby import router as nearby_router
from app.handlers.start import router as start_router
from app.handlers.visits import router as visits_router
from app.handlers.routes import router as routes_router
from app.handlers.support import router as support_router
from app.handlers.admin import router as admin_router
from app.handlers.recommend import router as recommend_router

def register_routers() -> None:
    dp.include_router(start_router)
    dp.include_router(help_router)
    dp.include_router(menu_router)
    dp.include_router(nearby_router)
    dp.include_router(visits_router)
    dp.include_router(routes_router)
    dp.include_router(support_router)
    dp.include_router(admin_router)
    dp.include_router(recommend_router)


async def create_tables() -> None:
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


async def main() -> None:
    register_routers()
    await create_tables()
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())