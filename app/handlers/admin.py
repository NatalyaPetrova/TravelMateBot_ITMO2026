from aiogram import F, Router
from aiogram.types import Message

from app.config import settings
from app.keyboards.admin import get_admin_menu
from app.keyboards.main_menu import get_main_menu
from app.services.admin_reply_service import (
    extract_user_id_from_support_message,
    send_admin_reply_to_user,
)
from app.services.admin_service import get_basic_stats

router = Router()


def is_admin(user_id: int) -> bool:
    return user_id in settings.admin_id_list


@router.message(F.text == "/admin")
async def open_admin(message: Message) -> None:
    if not is_admin(message.from_user.id):
        await message.answer("У вас нет доступа к административному режиму.")
        return

    await message.answer(
        "Административный режим открыт.",
        reply_markup=get_admin_menu()
    )


@router.message(F.text == "📊 Статистика")
async def show_stats(message: Message) -> None:
    if not is_admin(message.from_user.id):
        return

    stats = await get_basic_stats()

    text = (
        "<b>Базовая статистика системы</b>\n\n"
        f"👥 Пользователей: <b>{stats['users_count']}</b>\n"
        f"📍 Мест: <b>{stats['places_count']}</b>\n"
        f"🗺 Маршрутов: <b>{stats['routes_count']}</b>\n"
        f"✅ Посещений: <b>{stats['visits_count']}</b>"
    )

    await message.answer(text, reply_markup=get_admin_menu())


@router.message(F.text == "↩️ Назад в меню")
async def admin_back_to_menu(message: Message) -> None:
    if not is_admin(message.from_user.id):
        return

    await message.answer(
        "Вы вернулись в главное меню.",
        reply_markup=get_main_menu()
    )


@router.message(F.reply_to_message)
async def admin_reply_to_user(message: Message) -> None:
    if not is_admin(message.from_user.id):
        return

    original_text = message.reply_to_message.text or ""
    user_id = extract_user_id_from_support_message(original_text)

    if user_id is None:
        return

    reply_text = message.text
    if not reply_text:
        await message.answer("Не удалось отправить пустой ответ пользователю.")
        return

    try:
        await send_admin_reply_to_user(user_id=user_id, reply_text=reply_text)
        await message.answer("Ответ пользователю отправлен ✅")
    except Exception as e:
        await message.answer(f"Не удалось отправить ответ пользователю.\nОшибка: {e}")