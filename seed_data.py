import asyncio

from sqlalchemy import select

from app.database.models.category import Category
from app.database.models.place import Place
from app.database.models.route import Route
from app.database.models.route_point import RoutePoint
from app.database.session import async_session_maker


async def seed_categories_places_and_routes() -> None:
    async with async_session_maker() as session:
        # ---------- Категории ----------
        category_result = await session.execute(select(Category))
        categories = category_result.scalars().all()

        if not categories:
            museum = Category(name="Музеи", description="Музеи и выставочные пространства")
            cafe = Category(name="Кафе", description="Кафе и гастрономические точки")
            landmark = Category(name="Достопримечательности", description="Интересные места города")

            session.add_all([museum, cafe, landmark])
            await session.flush()
        else:
            museum = next((c for c in categories if c.name == "Музеи"), None)
            cafe = next((c for c in categories if c.name == "Кафе"), None)
            landmark = next((c for c in categories if c.name == "Достопримечательности"), None)

        # ---------- Места ----------
        place_result = await session.execute(select(Place))
        places = place_result.scalars().all()

        if not places:
            place_objects = [
                # ===== МУЗЕИ =====
                Place(
                    name="Эрмитаж",
                    description="Один из крупнейших художественных музеев мира.",
                    address="Санкт-Петербург, Дворцовая площадь, 2",
                    lat=59.9398,
                    lon=30.3146,
                    category_id=museum.category_id,
                    source="demo"
                ),
                Place(
                    name="Русский музей",
                    description="Крупнейшее собрание русского искусства.",
                    address="Санкт-Петербург, Инженерная улица, 4",
                    lat=59.9386,
                    lon=30.3326,
                    category_id=museum.category_id,
                    source="demo"
                ),
                Place(
                    name="Музей Фаберже",
                    description="Частный музей декоративно-прикладного искусства.",
                    address="Санкт-Петербург, набережная реки Фонтанки, 21",
                    lat=59.9349,
                    lon=30.3420,
                    category_id=museum.category_id,
                    source="demo"
                ),
                Place(
                    name="Кунсткамера",
                    description="Один из старейших музеев России.",
                    address="Санкт-Петербург, Университетская набережная, 3",
                    lat=59.9415,
                    lon=30.3047,
                    category_id=museum.category_id,
                    source="demo"
                ),
                Place(
                    name="Центральный военно-морской музей",
                    description="Один из крупнейших морских музеев мира.",
                    address="Санкт-Петербург, площадь Труда, 5",
                    lat=59.9287,
                    lon=30.2985,
                    category_id=museum.category_id,
                    source="demo"
                ),
                Place(
                    name="Музей Анны Ахматовой",
                    description="Литературный музей в Фонтанном доме.",
                    address="Санкт-Петербург, Литейный проспект, 53",
                    lat=59.9424,
                    lon=30.3477,
                    category_id=museum.category_id,
                    source="demo"
                ),

                # ===== ДОСТОПРИМЕЧАТЕЛЬНОСТИ =====
                Place(
                    name="Казанский собор",
                    description="Одна из самых известных достопримечательностей Санкт-Петербурга.",
                    address="Санкт-Петербург, Казанская площадь, 2",
                    lat=59.9343,
                    lon=30.3241,
                    category_id=landmark.category_id,
                    source="demo"
                ),
                Place(
                    name="Спас на Крови",
                    description="Храм-памятник в историческом центре города.",
                    address="Санкт-Петербург, набережная канала Грибоедова, 2Б",
                    lat=59.9401,
                    lon=30.3287,
                    category_id=landmark.category_id,
                    source="demo"
                ),
                Place(
                    name="Исаакиевский собор",
                    description="Одна из главных архитектурных доминант Санкт-Петербурга.",
                    address="Санкт-Петербург, Исаакиевская площадь, 4",
                    lat=59.9343,
                    lon=30.3061,
                    category_id=landmark.category_id,
                    source="demo"
                ),
                Place(
                    name="Новая Голландия",
                    description="Остров с парком, кафе и культурными площадками.",
                    address="Санкт-Петербург, набережная Адмиралтейского канала, 2",
                    lat=59.9299,
                    lon=30.2906,
                    category_id=landmark.category_id,
                    source="demo"
                ),
                Place(
                    name="Дом книги",
                    description="Знаковое место на Невском проспекте.",
                    address="Санкт-Петербург, Невский проспект, 28",
                    lat=59.9358,
                    lon=30.3255,
                    category_id=landmark.category_id,
                    source="demo"
                ),
                Place(
                    name="Севкабель Порт",
                    description="Общественное пространство с прогулочными зонами и видами на залив.",
                    address="Санкт-Петербург, Кожевенная линия, 40",
                    lat=59.9241,
                    lon=30.2409,
                    category_id=landmark.category_id,
                    source="demo"
                ),
                Place(
                    name="Стрелка Васильевского острова",
                    description="Одна из самых узнаваемых панорамных точек города.",
                    address="Санкт-Петербург, Биржевая площадь",
                    lat=59.9445,
                    lon=30.3060,
                    category_id=landmark.category_id,
                    source="demo"
                ),
                Place(
                    name="Петропавловская крепость",
                    description="Историческое ядро Санкт-Петербурга.",
                    address="Санкт-Петербург, Петропавловская крепость, 3",
                    lat=59.9502,
                    lon=30.3165,
                    category_id=landmark.category_id,
                    source="demo"
                ),

                # ===== КАФЕ =====
                Place(
                    name="Пышечная на Конюшенной",
                    description="Знаменитое место с легендарными пышками.",
                    address="Санкт-Петербург, Большая Конюшенная улица, 25",
                    lat=59.9381,
                    lon=30.3227,
                    category_id=cafe.category_id,
                    source="demo"
                ),
                Place(
                    name="Буше на Невском",
                    description="Популярная городская пекарня-кафе.",
                    address="Санкт-Петербург, Невский проспект, 114-116",
                    lat=59.9309,
                    lon=30.3605,
                    category_id=cafe.category_id,
                    source="demo"
                ),
                Place(
                    name="Кофе на кухне",
                    description="Уютное кафе в центре города.",
                    address="Санкт-Петербург, набережная реки Фонтанки, 17",
                    lat=59.9360,
                    lon=30.3450,
                    category_id=cafe.category_id,
                    source="demo"
                ),
                Place(
                    name="Zoom Cafe",
                    description="Популярное кафе с атмосферным интерьером.",
                    address="Санкт-Петербург, Гороховая улица, 22",
                    lat=59.9303,
                    lon=30.3204,
                    category_id=cafe.category_id,
                    source="demo"
                ),
                Place(
                    name="Marketplace на Невском",
                    description="Современное городское кафе в центре.",
                    address="Санкт-Петербург, Невский проспект, 24",
                    lat=59.9354,
                    lon=30.3244,
                    category_id=cafe.category_id,
                    source="demo"
                ),
                Place(
                    name="Mickey & Monkeys",
                    description="Кафе с десертами и авторскими завтраками.",
                    address="Санкт-Петербург, Гороховая улица, 27",
                    lat=59.9296,
                    lon=30.3208,
                    category_id=cafe.category_id,
                    source="demo"
                ),
            ]

            session.add_all(place_objects)
            await session.flush()
            places = place_objects

        # ---------- Маршруты ----------
        route_result = await session.execute(select(Route))
        routes = route_result.scalars().all()

        if routes:
            print("Маршруты уже существуют.")
            await session.commit()
            return

        places_by_name = {place.name: place for place in places}

        route_objects = [
            # Гастрономические
            Route(
                title="Пышки и легенды Невского",
                theme="Гастрономический маршрут",
                category="gastro",
                description="Маршрут по атмосферным гастрономическим точкам и знаковым местам центра."
            ),
            Route(
                title="Вкус центра Петербурга",
                theme="Гастрономический маршрут",
                category="gastro",
                description="Прогулка по центру города с акцентом на популярные кафе и городскую атмосферу."
            ),
            Route(
                title="Кофейная прогулка",
                theme="Гастрономический маршрут",
                category="gastro",
                description="Небольшой маршрут для любителей кофе и городских прогулок."
            ),

            # Культурные
            Route(
                title="Культурный центр",
                theme="Культурный маршрут",
                category="culture",
                description="Маршрут по главным культурным объектам исторического центра Санкт-Петербурга."
            ),
            Route(
                title="Музейный маршрут",
                theme="Культурный маршрут",
                category="culture",
                description="Подборка известных музейных пространств и культурных точек."
            ),
            Route(
                title="Петербург классический",
                theme="Культурный маршрут",
                category="culture",
                description="Классический маршрут по самым узнаваемым культурным символам города."
            ),

            # Прогулочные
            Route(
                title="Северный колорит",
                theme="Прогулочный маршрут",
                category="walk",
                description="Маршрут для знакомства с архитектурой и атмосферой Петербурга."
            ),
            Route(
                title="Прогулка по каналам",
                theme="Прогулочный маршрут",
                category="walk",
                description="Спокойная прогулка по живописным местам центра города."
            ),
            Route(
                title="Исторический центр",
                theme="Прогулочный маршрут",
                category="walk",
                description="Маршрут по основным точкам исторического центра с удобной логикой перемещения."
            ),
        ]

        session.add_all(route_objects)
        await session.flush()

        routes_by_title = {route.title: route for route in route_objects}

        route_points = [
            # ---------- Пышки и легенды Невского ----------
            RoutePoint(
                route_id=routes_by_title["Пышки и легенды Невского"].route_id,
                place_id=places_by_name["Пышечная на Конюшенной"].place_id,
                order_number=1
            ),
            RoutePoint(
                route_id=routes_by_title["Пышки и легенды Невского"].route_id,
                place_id=places_by_name["Казанский собор"].place_id,
                order_number=2
            ),
            RoutePoint(
                route_id=routes_by_title["Пышки и легенды Невского"].route_id,
                place_id=places_by_name["Дом книги"].place_id,
                order_number=3
            ),

            # ---------- Вкус центра Петербурга ----------
            RoutePoint(
                route_id=routes_by_title["Вкус центра Петербурга"].route_id,
                place_id=places_by_name["Буше на Невском"].place_id,
                order_number=1
            ),
            RoutePoint(
                route_id=routes_by_title["Вкус центра Петербурга"].route_id,
                place_id=places_by_name["Marketplace на Невском"].place_id,
                order_number=2
            ),
            RoutePoint(
                route_id=routes_by_title["Вкус центра Петербурга"].route_id,
                place_id=places_by_name["Казанский собор"].place_id,
                order_number=3
            ),

            # ---------- Кофейная прогулка ----------
            RoutePoint(
                route_id=routes_by_title["Кофейная прогулка"].route_id,
                place_id=places_by_name["Кофе на кухне"].place_id,
                order_number=1
            ),
            RoutePoint(
                route_id=routes_by_title["Кофейная прогулка"].route_id,
                place_id=places_by_name["Zoom Cafe"].place_id,
                order_number=2
            ),
            RoutePoint(
                route_id=routes_by_title["Кофейная прогулка"].route_id,
                place_id=places_by_name["Mickey & Monkeys"].place_id,
                order_number=3
            ),

            # ---------- Культурный центр ----------
            RoutePoint(
                route_id=routes_by_title["Культурный центр"].route_id,
                place_id=places_by_name["Эрмитаж"].place_id,
                order_number=1
            ),
            RoutePoint(
                route_id=routes_by_title["Культурный центр"].route_id,
                place_id=places_by_name["Русский музей"].place_id,
                order_number=2
            ),
            RoutePoint(
                route_id=routes_by_title["Культурный центр"].route_id,
                place_id=places_by_name["Спас на Крови"].place_id,
                order_number=3
            ),

            # ---------- Музейный маршрут ----------
            RoutePoint(
                route_id=routes_by_title["Музейный маршрут"].route_id,
                place_id=places_by_name["Музей Фаберже"].place_id,
                order_number=1
            ),
            RoutePoint(
                route_id=routes_by_title["Музейный маршрут"].route_id,
                place_id=places_by_name["Кунсткамера"].place_id,
                order_number=2
            ),
            RoutePoint(
                route_id=routes_by_title["Музейный маршрут"].route_id,
                place_id=places_by_name["Центральный военно-морской музей"].place_id,
                order_number=3
            ),

            # ---------- Петербург классический ----------
            RoutePoint(
                route_id=routes_by_title["Петербург классический"].route_id,
                place_id=places_by_name["Казанский собор"].place_id,
                order_number=1
            ),
            RoutePoint(
                route_id=routes_by_title["Петербург классический"].route_id,
                place_id=places_by_name["Исаакиевский собор"].place_id,
                order_number=2
            ),
            RoutePoint(
                route_id=routes_by_title["Петербург классический"].route_id,
                place_id=places_by_name["Эрмитаж"].place_id,
                order_number=3
            ),

            # ---------- Северный колорит ----------
            RoutePoint(
                route_id=routes_by_title["Северный колорит"].route_id,
                place_id=places_by_name["Петропавловская крепость"].place_id,
                order_number=1
            ),
            RoutePoint(
                route_id=routes_by_title["Северный колорит"].route_id,
                place_id=places_by_name["Стрелка Васильевского острова"].place_id,
                order_number=2
            ),
            RoutePoint(
                route_id=routes_by_title["Северный колорит"].route_id,
                place_id=places_by_name["Эрмитаж"].place_id,
                order_number=3
            ),

            # ---------- Прогулка по каналам ----------
            RoutePoint(
                route_id=routes_by_title["Прогулка по каналам"].route_id,
                place_id=places_by_name["Спас на Крови"].place_id,
                order_number=1
            ),
            RoutePoint(
                route_id=routes_by_title["Прогулка по каналам"].route_id,
                place_id=places_by_name["Дом книги"].place_id,
                order_number=2
            ),
            RoutePoint(
                route_id=routes_by_title["Прогулка по каналам"].route_id,
                place_id=places_by_name["Казанский собор"].place_id,
                order_number=3
            ),

            # ---------- Исторический центр ----------
            RoutePoint(
                route_id=routes_by_title["Исторический центр"].route_id,
                place_id=places_by_name["Исаакиевский собор"].place_id,
                order_number=1
            ),
            RoutePoint(
                route_id=routes_by_title["Исторический центр"].route_id,
                place_id=places_by_name["Новая Голландия"].place_id,
                order_number=2
            ),
            RoutePoint(
                route_id=routes_by_title["Исторический центр"].route_id,
                place_id=places_by_name["Севкабель Порт"].place_id,
                order_number=3
            ),
        ]

        session.add_all(route_points)
        await session.commit()
        print("Тестовые данные и маршруты успешно добавлены.")


if __name__ == "__main__":
    asyncio.run(seed_categories_places_and_routes())


# import asyncio
#
# from sqlalchemy import select
#
# from app.database.models.category import Category
# from app.database.models.place import Place
# from app.database.models.route import Route
# from app.database.models.route_point import RoutePoint
# from app.database.session import async_session_maker
#
#
# async def seed_categories_places_and_routes() -> None:
#     async with async_session_maker() as session:
#         # ---------- Категории ----------
#         category_result = await session.execute(select(Category))
#         categories = category_result.scalars().all()
#
#         if not categories:
#             museum = Category(name="Музеи", description="Музеи и выставочные пространства")
#             cafe = Category(name="Кафе", description="Кафе и гастрономические точки")
#             landmark = Category(name="Достопримечательности", description="Интересные места города")
#
#             session.add_all([museum, cafe, landmark])
#             await session.flush()
#         else:
#             museum = next((c for c in categories if c.name == "Музеи"), None)
#             cafe = next((c for c in categories if c.name == "Кафе"), None)
#             landmark = next((c for c in categories if c.name == "Достопримечательности"), None)
#
#         # ---------- Места ----------
#         place_result = await session.execute(select(Place))
#         places = place_result.scalars().all()
#
#         if not places:
#             place_objects = [
#                 Place(
#                     name="Эрмитаж",
#                     description="Один из крупнейших художественных музеев мира.",
#                     address="Санкт-Петербург, Дворцовая площадь, 2",
#                     lat=59.9398,
#                     lon=30.3146,
#                     category_id=museum.category_id,
#                     source="demo"
#                 ),
#                 Place(
#                     name="Казанский собор",
#                     description="Одна из самых известных достопримечательностей Санкт-Петербурга.",
#                     address="Санкт-Петербург, Казанская площадь, 2",
#                     lat=59.9343,
#                     lon=30.3241,
#                     category_id=landmark.category_id,
#                     source="demo"
#                 ),
#                 Place(
#                     name="Пышечная на Конюшенной",
#                     description="Знаменитое место с легендарными пышками.",
#                     address="Санкт-Петербург, Большая Конюшенная улица, 25",
#                     lat=59.9381,
#                     lon=30.3227,
#                     category_id=cafe.category_id,
#                     source="demo"
#                 ),
#                 Place(
#                     name="Русский музей",
#                     description="Крупнейшее собрание русского искусства.",
#                     address="Санкт-Петербург, Инженерная улица, 4",
#                     lat=59.9386,
#                     lon=30.3326,
#                     category_id=museum.category_id,
#                     source="demo"
#                 ),
#                 Place(
#                     name="Спас на Крови",
#                     description="Храм-памятник в историческом центре города.",
#                     address="Санкт-Петербург, набережная канала Грибоедова, 2Б",
#                     lat=59.9401,
#                     lon=30.3287,
#                     category_id=landmark.category_id,
#                     source="demo"
#                 ),
#                 Place(
#                     name="Исаакиевский собор",
#                     description="Одна из главных архитектурных доминант Санкт-Петербурга.",
#                     address="Санкт-Петербург, Исаакиевская площадь, 4",
#                     lat=59.9343,
#                     lon=30.3061,
#                     category_id=landmark.category_id,
#                     source="demo"
#                 ),
#                 Place(
#                     name="Музей Фаберже",
#                     description="Частный музей декоративно-прикладного искусства.",
#                     address="Санкт-Петербург, набережная реки Фонтанки, 21",
#                     lat=59.9349,
#                     lon=30.3420,
#                     category_id=museum.category_id,
#                     source="demo"
#                 ),
#                 Place(
#                     name="Севкабель Порт",
#                     description="Общественное пространство с прогулочными зонами и кафе.",
#                     address="Санкт-Петербург, Кожевенная линия, 40",
#                     lat=59.9241,
#                     lon=30.2409,
#                     category_id=landmark.category_id,
#                     source="demo"
#                 ),
#                 Place(
#                     name="Буше на Невском",
#                     description="Популярная городская пекарня-кафе.",
#                     address="Санкт-Петербург, Невский проспект, 114-116",
#                     lat=59.9309,
#                     lon=30.3605,
#                     category_id=cafe.category_id,
#                     source="demo"
#                 ),
#                 Place(
#                     name="Кофе на кухне",
#                     description="Уютное кафе в центре города.",
#                     address="Санкт-Петербург, набережная реки Фонтанки, 17",
#                     lat=59.9360,
#                     lon=30.3450,
#                     category_id=cafe.category_id,
#                     source="demo"
#                 ),
#                 Place(
#                     name="Новая Голландия",
#                     description="Остров с парком, кафе и культурными площадками.",
#                     address="Санкт-Петербург, набережная Адмиралтейского канала, 2",
#                     lat=59.9299,
#                     lon=30.2906,
#                     category_id=landmark.category_id,
#                     source="demo"
#                 ),
#                 Place(
#                     name="Дом книги",
#                     description="Знаковое место на Невском проспекте.",
#                     address="Санкт-Петербург, Невский проспект, 28",
#                     lat=59.9358,
#                     lon=30.3255,
#                     category_id=landmark.category_id,
#                     source="demo"
#                 ),
#             ]
#
#             session.add_all(place_objects)
#             await session.flush()
#             places = place_objects
#
#         # ---------- Маршруты ----------
#         route_result = await session.execute(select(Route))
#         routes = route_result.scalars().all()
#
#         if routes:
#             print("Маршруты уже существуют.")
#             await session.commit()
#             return
#
#         places_by_name = {place.name: place for place in places}
#
#         route_objects = [
#             # Гастрономические
#             Route(
#                 title="Пышки и легенды Невского",
#                 theme="Гастрономический маршрут",
#                 category="gastro",
#                 description="Маршрут по атмосферным гастрономическим точкам и знаковым местам центра."
#             ),
#             Route(
#                 title="Вкус центра Петербурга",
#                 theme="Гастрономический маршрут",
#                 category="gastro",
#                 description="Прогулка по центру города с акцентом на популярные кафе и городскую атмосферу."
#             ),
#             Route(
#                 title="Кофейная прогулка",
#                 theme="Гастрономический маршрут",
#                 category="gastro",
#                 description="Небольшой маршрут для любителей кофе и городских прогулок."
#             ),
#
#             # Культурные
#             Route(
#                 title="Культурный центр",
#                 theme="Культурный маршрут",
#                 category="culture",
#                 description="Маршрут по главным культурным объектам исторического центра Санкт-Петербурга."
#             ),
#             Route(
#                 title="Музейный маршрут",
#                 theme="Культурный маршрут",
#                 category="culture",
#                 description="Подборка известных музейных пространств и культурных точек."
#             ),
#             Route(
#                 title="Петербург классический",
#                 theme="Культурный маршрут",
#                 category="culture",
#                 description="Классический маршрут по самым узнаваемым культурным символам города."
#             ),
#
#             # Прогулочные
#             Route(
#                 title="Северный колорит",
#                 theme="Прогулочный маршрут",
#                 category="walk",
#                 description="Маршрут для знакомства с архитектурой и атмосферой Петербурга."
#             ),
#             Route(
#                 title="Прогулка по каналам",
#                 theme="Прогулочный маршрут",
#                 category="walk",
#                 description="Спокойная прогулка по живописным местам центра города."
#             ),
#             Route(
#                 title="Исторический центр",
#                 theme="Прогулочный маршрут",
#                 category="walk",
#                 description="Маршрут по основным точкам исторического центра с удобной логикой перемещения."
#             ),
#         ]
#
#         session.add_all(route_objects)
#         await session.flush()
#
#         routes_by_title = {route.title: route for route in route_objects}
#
#         route_points = [
#             # ---------- Пышки и легенды Невского ----------
#             RoutePoint(
#                 route_id=routes_by_title["Пышки и легенды Невского"].route_id,
#                 place_id=places_by_name["Пышечная на Конюшенной"].place_id,
#                 order_number=1
#             ),
#             RoutePoint(
#                 route_id=routes_by_title["Пышки и легенды Невского"].route_id,
#                 place_id=places_by_name["Казанский собор"].place_id,
#                 order_number=2
#             ),
#             RoutePoint(
#                 route_id=routes_by_title["Пышки и легенды Невского"].route_id,
#                 place_id=places_by_name["Дом книги"].place_id,
#                 order_number=3
#             ),
#
#             # ---------- Вкус центра Петербурга ----------
#             RoutePoint(
#                 route_id=routes_by_title["Вкус центра Петербурга"].route_id,
#                 place_id=places_by_name["Буше на Невском"].place_id,
#                 order_number=1
#             ),
#             RoutePoint(
#                 route_id=routes_by_title["Вкус центра Петербурга"].route_id,
#                 place_id=places_by_name["Казанский собор"].place_id,
#                 order_number=2
#             ),
#             RoutePoint(
#                 route_id=routes_by_title["Вкус центра Петербурга"].route_id,
#                 place_id=places_by_name["Пышечная на Конюшенной"].place_id,
#                 order_number=3
#             ),
#
#             # ---------- Кофейная прогулка ----------
#             RoutePoint(
#                 route_id=routes_by_title["Кофейная прогулка"].route_id,
#                 place_id=places_by_name["Кофе на кухне"].place_id,
#                 order_number=1
#             ),
#             RoutePoint(
#                 route_id=routes_by_title["Кофейная прогулка"].route_id,
#                 place_id=places_by_name["Дом книги"].place_id,
#                 order_number=2
#             ),
#             RoutePoint(
#                 route_id=routes_by_title["Кофейная прогулка"].route_id,
#                 place_id=places_by_name["Буше на Невском"].place_id,
#                 order_number=3
#             ),
#
#             # ---------- Культурный центр ----------
#             RoutePoint(
#                 route_id=routes_by_title["Культурный центр"].route_id,
#                 place_id=places_by_name["Эрмитаж"].place_id,
#                 order_number=1
#             ),
#             RoutePoint(
#                 route_id=routes_by_title["Культурный центр"].route_id,
#                 place_id=places_by_name["Русский музей"].place_id,
#                 order_number=2
#             ),
#             RoutePoint(
#                 route_id=routes_by_title["Культурный центр"].route_id,
#                 place_id=places_by_name["Спас на Крови"].place_id,
#                 order_number=3
#             ),
#
#             # ---------- Музейный маршрут ----------
#             RoutePoint(
#                 route_id=routes_by_title["Музейный маршрут"].route_id,
#                 place_id=places_by_name["Музей Фаберже"].place_id,
#                 order_number=1
#             ),
#             RoutePoint(
#                 route_id=routes_by_title["Музейный маршрут"].route_id,
#                 place_id=places_by_name["Русский музей"].place_id,
#                 order_number=2
#             ),
#             RoutePoint(
#                 route_id=routes_by_title["Музейный маршрут"].route_id,
#                 place_id=places_by_name["Эрмитаж"].place_id,
#                 order_number=3
#             ),
#
#             # ---------- Петербург классический ----------
#             RoutePoint(
#                 route_id=routes_by_title["Петербург классический"].route_id,
#                 place_id=places_by_name["Казанский собор"].place_id,
#                 order_number=1
#             ),
#             RoutePoint(
#                 route_id=routes_by_title["Петербург классический"].route_id,
#                 place_id=places_by_name["Исаакиевский собор"].place_id,
#                 order_number=2
#             ),
#             RoutePoint(
#                 route_id=routes_by_title["Петербург классический"].route_id,
#                 place_id=places_by_name["Эрмитаж"].place_id,
#                 order_number=3
#             ),
#
#             # ---------- Северный колорит ----------
#             RoutePoint(
#                 route_id=routes_by_title["Северный колорит"].route_id,
#                 place_id=places_by_name["Казанский собор"].place_id,
#                 order_number=1
#             ),
#             RoutePoint(
#                 route_id=routes_by_title["Северный колорит"].route_id,
#                 place_id=places_by_name["Спас на Крови"].place_id,
#                 order_number=2
#             ),
#             RoutePoint(
#                 route_id=routes_by_title["Северный колорит"].route_id,
#                 place_id=places_by_name["Эрмитаж"].place_id,
#                 order_number=3
#             ),
#
#             # ---------- Прогулка по каналам ----------
#             RoutePoint(
#                 route_id=routes_by_title["Прогулка по каналам"].route_id,
#                 place_id=places_by_name["Спас на Крови"].place_id,
#                 order_number=1
#             ),
#             RoutePoint(
#                 route_id=routes_by_title["Прогулка по каналам"].route_id,
#                 place_id=places_by_name["Дом книги"].place_id,
#                 order_number=2
#             ),
#             RoutePoint(
#                 route_id=routes_by_title["Прогулка по каналам"].route_id,
#                 place_id=places_by_name["Казанский собор"].place_id,
#                 order_number=3
#             ),
#
#             # ---------- Исторический центр ----------
#             RoutePoint(
#                 route_id=routes_by_title["Исторический центр"].route_id,
#                 place_id=places_by_name["Исаакиевский собор"].place_id,
#                 order_number=1
#             ),
#             RoutePoint(
#                 route_id=routes_by_title["Исторический центр"].route_id,
#                 place_id=places_by_name["Новая Голландия"].place_id,
#                 order_number=2
#             ),
#             RoutePoint(
#                 route_id=routes_by_title["Исторический центр"].route_id,
#                 place_id=places_by_name["Севкабель Порт"].place_id,
#                 order_number=3
#             ),
#         ]
#
#         session.add_all(route_points)
#         await session.commit()
#         print("Тестовые данные и маршруты успешно добавлены.")
#
#
# if __name__ == "__main__":
#     asyncio.run(seed_categories_places_and_routes())