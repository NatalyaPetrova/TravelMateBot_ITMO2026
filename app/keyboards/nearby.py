from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup


def get_nearby_categories_keyboard() -> InlineKeyboardMarkup:
    keyboard = [
        [
            InlineKeyboardButton(
                text="Достопримечательности",
                callback_data="nearby_cat:attractions"
            ),
        ],
        [
            InlineKeyboardButton(
                text="Музеи",
                callback_data="nearby_cat:museums"
            ),
        ],
        [
            InlineKeyboardButton(
                text="Кафе",
                callback_data="nearby_cat:cafes"
            ),
        ],
    ]
    return InlineKeyboardMarkup(inline_keyboard=keyboard)


def get_place_action_keyboard(
    place_id: int,
    lat: float,
    lon: float,
) -> InlineKeyboardMarkup:
    yandex_maps_url = f"https://yandex.ru/maps/?pt={lon},{lat}&z=17&l=map"

    keyboard = [
        [
            InlineKeyboardButton(
                text="🗺 Открыть в Яндекс Картах",
                url=yandex_maps_url
            )
        ]
    ]

    if place_id != 0:
        keyboard.append(
            [
                InlineKeyboardButton(
                    text="✅ Отметить посещение",
                    callback_data=f"visit:{place_id}"
                )
            ]
        )

    return InlineKeyboardMarkup(inline_keyboard=keyboard)