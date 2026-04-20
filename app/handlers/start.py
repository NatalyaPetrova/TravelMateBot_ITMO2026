from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message

from app.keyboards.main_menu import get_main_menu
from app.services.user_service import create_or_update_user

from html import escape

router = Router()


@router.message(CommandStart())
async def cmd_start(message: Message) -> None:
    await create_or_update_user(
        telegram_id=message.from_user.id,
        username=message.from_user.username
    )

    user_name = escape(message.from_user.first_name or "путешественник")

    text = (
        f"Привет, <b>{user_name}</b>! 👋\n\n"
        "Я TravelMateBot - туристический Telegram-бот.\n\n"
        "С моей помощью ты можешь:\n"
        "• найти интересные места рядом с тобой;\n"
        "• посмотреть готовые маршруты;\n"
        "• сохранять посещённые места;\n"
        "• получать рекомендации.\n\n"
        "Хочешь совет? Начни с кнопки" + " «Найти рядом»" + " и открой что-то новое прямо сейчас!"
    )

    await message.answer(text, reply_markup=get_main_menu())