from aiogram import F, Router
from aiogram.filters import Command
from aiogram.types import Message

from app.keyboards.main_menu import get_main_menu

router = Router()


@router.message(Command("menu"))
async def cmd_menu(message: Message) -> None:
    await message.answer(
        "Главное меню открыто. Выберите нужный раздел.",
        reply_markup=get_main_menu()
    )


@router.message(F.text == "↩️ Назад в меню")
async def back_to_menu(message: Message) -> None:
    await message.answer(
        "Вы вернулись в главное меню.",
        reply_markup=get_main_menu()
    )