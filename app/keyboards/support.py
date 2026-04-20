from aiogram.types import KeyboardButton, ReplyKeyboardMarkup


def get_support_keyboard() -> ReplyKeyboardMarkup:
    keyboard = [
        [KeyboardButton(text="↩️ Назад в меню")]
    ]

    return ReplyKeyboardMarkup(
        keyboard=keyboard,
        resize_keyboard=True,
        input_field_placeholder="Введите сообщение для поддержки"
    )