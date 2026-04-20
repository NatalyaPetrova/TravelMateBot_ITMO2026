from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup


def get_recommend_place_keyboard(place_id: int, lat: float, lon: float) -> InlineKeyboardMarkup:
    yandex_maps_url = f"https://yandex.ru/maps/?pt={lon},{lat}&z=17&l=map"

    keyboard = [
        [
            InlineKeyboardButton(
                text="🗺 Открыть в Яндекс Картах",
                url=yandex_maps_url
            )
        ],
        [
            InlineKeyboardButton(
                text="✅ Отметить посещение",
                callback_data=f"visit:{place_id}"
            )
        ]
    ]

    return InlineKeyboardMarkup(inline_keyboard=keyboard)