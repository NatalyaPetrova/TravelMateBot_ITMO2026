from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

router = Router()


@router.message(Command("help"))
async def cmd_help(message: Message) -> None:
    text = (
        "<b>Справка по командам:</b>\n\n"
        "/start - начать работу с ботом\n"
        "/menu - открыть главное меню\n"
        "/help - показать эту справку\n\n"
        "<b>Разделы бота:</b>\n"
        "📍 Найти рядом - поиск мест поблизости\n"
        "🗺 Маршруты - тематические маршруты\n"
        "✅ Мои посещения - история посещённых мест\n"
        "💡 Рекомендации - подбор интересных вариантов\n"
        "🆘 Поддержка - связь с администратором"
    )

    await message.answer(text)