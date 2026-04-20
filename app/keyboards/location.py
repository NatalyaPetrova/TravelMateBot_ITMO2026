from aiogram.types import KeyboardButton, ReplyKeyboardMarkup


def get_location_keyboard() -> ReplyKeyboardMarkup:
    keyboard = [
        [KeyboardButton(text="📍 Отправить геопозицию", request_location=True)],
        [KeyboardButton(text="↩️ Назад в меню")]
    ]

    return ReplyKeyboardMarkup(
        keyboard=keyboard,
        resize_keyboard=True,
        one_time_keyboard=True,
        input_field_placeholder="Отправьте геопозицию"
    )