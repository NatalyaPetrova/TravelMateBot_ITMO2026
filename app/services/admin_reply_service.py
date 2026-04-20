import re

from app.bot import bot


def extract_user_id_from_support_message(text: str) -> int | None:
    if not text:
        return None

    match = re.search(r"USER_ID:\s*([0-9]+)", text)
    if match:
        return int(match.group(1))

    return None


async def send_admin_reply_to_user(user_id: int, reply_text: str) -> None:
    message_text = (
        "<b>Ответ от поддержки</b>\n\n"
        f"{reply_text}"
    )
    await bot.send_message(chat_id=user_id, text=message_text)