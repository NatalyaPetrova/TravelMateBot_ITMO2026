# from aiogram import F, Router
# from aiogram.filters import Command
# from aiogram.types import Message
#
# from app.keyboards.recommend import get_recommend_place_keyboard
# from app.services.recommend_service import get_user_recommendations
#
# router = Router()
#
#
# async def show_recommendations(message: Message) -> None:
#     telegram_id = message.from_user.id
#     recommendations = await get_user_recommendations(telegram_id, limit=5)
#
#     if not recommendations:
#
#         await message.answer(
#             "Пока не удалось подобрать рекомендации.\n\n"
#             "Попробуйте сначала отметить несколько посещённых мест."
#         )
#         return
#
#     await message.answer("Вот рекомендации, которые могут вам подойти:")
#
#     for place in recommendations:
#         text = (
#             f"<b>{place.name}</b>\n"
#             f"🏠 Адрес: {place.address or 'не указан'}"
#         )
#
#         await message.answer(
#             text,
#             reply_markup=get_recommend_place_keyboard(
#                 place_id=place.place_id,
#                 lat=place.lat,
#                 lon=place.lon
#             )
#         )
#
#
#
#
# @router.message(Command("recommend"))
# async def recommend_command(message: Message) -> None:
#     await show_recommendations(message)
#
#
# @router.message(F.text == "💡 Рекомендации")
# async def recommend_button(message: Message) -> None:
#     await show_recommendations(message)


from aiogram import F, Router
from aiogram.filters import Command
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup, Message
from html import escape


from app.services.recommend_service import get_user_recommendations

router = Router()


def build_recommend_keyboard(place_id: int, lat: float, lon: float) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="🗺 Открыть в Яндекс Картах",
                    url=f"https://yandex.ru/maps/?pt={lon},{lat}&z=17&l=map"
                )
            ],
            [
                InlineKeyboardButton(
                    text="✅ Отметить посещение",
                    callback_data=f"visit_local:{place_id}"
                )
            ]
        ]
    )


async def show_recommendations(message: Message) -> None:
    recommendations = await get_user_recommendations(message.from_user.id, limit=5)

    if not recommendations:
        await message.answer(
            "Сейчас рекомендации недоступны. Проверьте, что база заполнена тестовыми местами."
        )
        return

    await message.answer("Вот места, которые могут вам понравиться:")

    for place in recommendations:
        text = (
            f"<b>{place.name}</b>\n"
            f"🏠 Адрес: {place.address or 'не указан'}"
        )

        await message.answer(
            text,
            reply_markup=build_recommend_keyboard(
                place_id=place.place_id,
                lat=place.lat,
                lon=place.lon
            )
        )

@router.message(Command("recommend"))
async def recommend_command(message: Message) -> None:
    await show_recommendations(message)


@router.message(F.text == "💡 Рекомендации")
async def recommend_button(message: Message) -> None:
    await show_recommendations(message)