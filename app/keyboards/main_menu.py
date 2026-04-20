from aiogram.types import KeyboardButton, ReplyKeyboardMarkup


def get_main_menu() -> ReplyKeyboardMarkup:
    keyboard = [
        [KeyboardButton(text="📍 Найти рядом")],
        [KeyboardButton(text="🗺 Маршруты")],
        [KeyboardButton(text="✅ Мои посещения")],
        [KeyboardButton(text="💡 Рекомендации")],
        [KeyboardButton(text="🆘 Поддержка")],
    ]

    return ReplyKeyboardMarkup(
        keyboard=keyboard,
        resize_keyboard=True,
        input_field_placeholder="Выберите действие"
    )