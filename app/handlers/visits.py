from aiogram import F, Router
from aiogram.types import Message

from app.services.visits_service import get_user_visits, get_user_visits_count

from html import escape

router = Router()


@router.message(F.text == "✅ Мои посещения")
async def show_user_visits(message: Message) -> None:
    telegram_id = message.from_user.id

    visits = await get_user_visits(telegram_id)
    visits_count = await get_user_visits_count(telegram_id)

    if not visits:
        await message.answer(
            "У вас пока нет отмеченных посещений.\n\n"
            "Найдите место через раздел «Рекомендации» и отметьте его как посещённое."
        )
        return

    header = (
        f"<b>Мои посещения</b>\n\n"
        f"Всего отмечено мест: <b>{visits_count}</b>\n\n"
        f"Последние посещения:\n"
    )
    await message.answer(header)

    for index, item in enumerate(visits[:10], start=1):
        visited_at = item["visited_at"].strftime("%d.%m.%Y %H:%M")

        text = (
            f"<b>{index}. {item['place_name']}</b>\n"
            f"📅 Дата отметки: {visited_at}\n"
            f"🏠 Адрес: {item['place_address'] or 'не указан'}\n"
            f"📝 Описание: {item['place_description'] or 'описание отсутствует'}"
        )
        await message.answer(text)