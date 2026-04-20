from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup


def get_route_categories_keyboard() -> InlineKeyboardMarkup:
    keyboard = [
        [InlineKeyboardButton(text="🍽 Гастрономические", callback_data="route_category:gastro")],
        [InlineKeyboardButton(text="🏛 Культурные", callback_data="route_category:culture")],
        [InlineKeyboardButton(text="🚶 Прогулочные", callback_data="route_category:walk")],
    ]
    return InlineKeyboardMarkup(inline_keyboard=keyboard)


def get_routes_keyboard(routes: list[dict]) -> InlineKeyboardMarkup:
    keyboard = []

    for route in routes:
        keyboard.append([
            InlineKeyboardButton(
                text=route["title"],
                callback_data=f"route:{route['route_id']}"
            )
        ])

    return InlineKeyboardMarkup(inline_keyboard=keyboard)