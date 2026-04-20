# from aiogram import F, Router
# from aiogram.types import CallbackQuery, Message
#
# from app.keyboards.routes import get_routes_keyboard
# from app.services.routes_service import get_all_routes, get_route_with_points
#
# router = Router()
#
#
# @router.message(F.text == "🗺 Маршруты")
# async def show_routes(message: Message) -> None:
#     routes = await get_all_routes()
#
#     if not routes:
#         await message.answer("Пока нет доступных маршрутов.")
#         return
#
#     await message.answer(
#         "Выберите тематический маршрут:",
#         reply_markup=get_routes_keyboard(routes)
#     )
#
#
# @router.callback_query(F.data.startswith("route:"))
# async def show_route_details(callback: CallbackQuery) -> None:
#     route_id = int(callback.data.split(":")[1])
#     route = await get_route_with_points(route_id)
#
#     if route is None:
#         await callback.message.answer("Маршрут не найден.")
#         await callback.answer()
#         return
#
#     header = (
#         f"<b>{route['title']}</b>\n"
#         f"🎯 Тема: {route['theme'] or 'не указана'}\n"
#         f"📝 Описание: {route['description'] or 'описание отсутствует'}\n\n"
#         f"<b>Точки маршрута:</b>"
#     )
#     await callback.message.answer(header)
#
#     for point in route["points"]:
#         text = (
#             f"<b>{point['order_number']}. {point['place_name']}</b>\n"
#             f"🏠 Адрес: {point['place_address'] or 'не указан'}\n"
#             f"📝 Описание: {point['place_description'] or 'описание отсутствует'}"
#         )
#         await callback.message.answer(text)
#
#     await callback.answer()

from aiogram import F, Router
from aiogram.types import CallbackQuery, Message
from html import escape
from app.keyboards.routes import get_route_categories_keyboard, get_routes_keyboard
from app.services.routes_service import get_route_with_points, get_routes_by_category

router = Router()


def build_yandex_maps_url(lat: float, lon: float) -> str:
    return f"https://yandex.ru/maps/?pt={lon},{lat}&z=17&l=map"


@router.message(F.text == "🗺 Маршруты")
async def show_route_categories(message: Message) -> None:
    await message.answer(
        "Выберите тип маршрутов:",
        reply_markup=get_route_categories_keyboard()
    )


@router.callback_query(F.data.startswith("route_category:"))
async def show_routes_by_category(callback: CallbackQuery) -> None:
    category = callback.data.split(":")[1]
    routes = await get_routes_by_category(category)

    if not routes:
        await callback.message.answer("В этой категории пока нет маршрутов.")
        await callback.answer()
        return

    await callback.message.answer(
        "Выберите маршрут:",
        reply_markup=get_routes_keyboard(routes)
    )
    await callback.answer()


@router.callback_query(F.data.startswith("route:"))
async def show_route_details(callback: CallbackQuery) -> None:
    route_id = int(callback.data.split(":")[1])
    route = await get_route_with_points(route_id)

    if route is None:
        await callback.message.answer("Маршрут не найден.")
        await callback.answer()
        return

    header = (
        f"<b>{route['title']}</b>\n"
        f"🎯 Тема: {route['theme'] or 'не указана'}\n"
        f"📝 Описание: {route['description'] or 'описание отсутствует'}\n\n"
        f"<b>Точки маршрута:</b>"
    )
    await callback.message.answer(header)

    for point in route["points"]:
        map_url = build_yandex_maps_url(point["lat"], point["lon"])

        text = (
            f"<b>{point['order_number']}. {point['place_name']}</b>\n"
            f"🏠 Адрес: {point['place_address'] or 'не указан'}"
        )

        from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
        keyboard = InlineKeyboardMarkup(
            inline_keyboard=[
                [InlineKeyboardButton(text="🗺 Открыть в Яндекс Картах", url=map_url)]
            ]
        )

        await callback.message.answer(text, reply_markup=keyboard)

    await callback.answer()