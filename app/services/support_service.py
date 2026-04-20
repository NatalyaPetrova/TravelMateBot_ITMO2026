from app.bot import bot
from app.config import settings


async def send_support_message_to_admins(user_id: int, username: str | None, text: str) -> None:
    username_part = f"@{username}" if username else "username не указан"

    message_text = (
        "<b>Новое сообщение в поддержку</b>\n\n"
        f"USER_ID: <code>{user_id}</code>\n"
        f"USERNAME: {username_part}\n\n"
        f"💬 Сообщение:\n{text}"
    )

    for admin_id in settings.admin_id_list:
        await bot.send_message(chat_id=admin_id, text=message_text)