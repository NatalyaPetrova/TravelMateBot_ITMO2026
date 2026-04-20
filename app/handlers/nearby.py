from aiogram import F, Router
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message

from app.keyboards.location import get_location_keyboard
from app.keyboards.nearby import (
    get_nearby_categories_keyboard,
    get_place_action_keyboard,
)
from app.services.places_service import get_nearby_places
from app.services.visits_service import add_visit
from app.states.nearby_state import NearbyState


from html import escape


router = Router()



async def start_nearby_flow(message: Message, state: FSMContext) -> None:
    await state.set_state(NearbyState.choosing_category)
    await message.answer(
        "Выберите, что именно искать рядом:",
        reply_markup=get_nearby_categories_keyboard()
    )


@router.message(Command("nearby"))
async def nearby_command(message: Message, state: FSMContext) -> None:
    await start_nearby_flow(message, state)


@router.message(F.text == "📍 Найти рядом")
async def nearby_button(message: Message, state: FSMContext) -> None:
    await start_nearby_flow(message, state)


@router.callback_query(F.data.startswith("nearby_cat:"))
async def choose_nearby_category(callback: CallbackQuery, state: FSMContext) -> None:
    category = callback.data.split(":")[1]
    await state.update_data(category=category)
    await state.set_state(NearbyState.waiting_for_location)

    await callback.message.answer(
        "Теперь отправьте свою геопозицию, чтобы я выполнил поиск.",
        reply_markup=get_location_keyboard()
    )
    await callback.answer()


@router.message(NearbyState.waiting_for_location, F.location)
async def handle_location(message: Message, state: FSMContext) -> None:
    user_lat = message.location.latitude
    user_lon = message.location.longitude

    data = await state.get_data()
    category = data.get("category", "attractions")

    await message.answer("Геопозиция получена. Выполняю поиск...")

    nearby_places, error = await get_nearby_places(
        user_lat,
        user_lon,
        limit=5,
        category=category
    )

    if error:
        await message.answer(
            "Не удалось получить данные из внешнего сервиса.\n"
            f"Текст ошибки:\n<code>{error}</code>"
        )
        await state.clear()
        return

    if not nearby_places:
        await message.answer(
            "Внешний сервис не вернул объектов по выбранной категории рядом с вами."
        )
        await state.clear()
        return

    await message.answer("Вот что удалось найти рядом с вами:")

    for item in nearby_places:
        place = item["place"]
        distance_km = item["distance_km"]

        text = (
            f"<b>{place.get('name')}</b>\n"
            f"Расстояние: {distance_km} км\n"
            f"Адрес: {place.get('address')}\n"

        )

        await message.answer(
            text,
            reply_markup=get_place_action_keyboard(
                place_id=0,
                lat=place.get("lat"),
                lon=place.get("lon")
            )
        )

    await state.clear()


@router.message(NearbyState.waiting_for_location)
async def location_not_received(message: Message) -> None:
    await message.answer(
        "Мне нужна именно геопозиция через кнопку «📍 Отправить геопозицию»."
    )


# @router.callback_query(F.data.startswith("visit:"))
# async def handle_visit(callback: CallbackQuery) -> None:
#     place_id = int(callback.data.split(":")[1])
#
#     if place_id == 0:
#         await callback.message.answer(
#             "Внешние объекты пока не сохраняются в историю. "
#             "Позже мы можем добавить сохранение и для них."
#         )
#         await callback.answer()
#         return
#
#     success = await add_visit(callback.from_user.id, place_id)
#
#     if success:
#         await callback.message.answer("Место сохранено в истории посещений ✅")
#     else:
#         await callback.message.answer("Это место уже было отмечено ранее.")
#
#     await callback.answer()

@router.callback_query(F.data.startswith("visit_local:"))
async def handle_local_visit(callback: CallbackQuery) -> None:
    place_id = int(callback.data.split(":")[1])

    success = await add_visit(callback.from_user.id, place_id)

    if success:
        await callback.message.answer("Место сохранено в истории посещений ✅")
    else:
        await callback.message.answer("Это место уже было отмечено ранее.")

    await callback.answer()


@router.callback_query(F.data.startswith("visit:"))
async def handle_old_visit(callback: CallbackQuery) -> None:
    place_id = int(callback.data.split(":")[1])

    success = await add_visit(callback.from_user.id, place_id)

    if success:
        await callback.message.answer("Место сохранено в истории посещений ✅")
    else:
        await callback.message.answer("Это место уже было отмечено ранее.")

    await callback.answer()