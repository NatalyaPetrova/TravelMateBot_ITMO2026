from aiogram import F, Router
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from app.keyboards.main_menu import get_main_menu
from app.keyboards.support import get_support_keyboard
from app.services.support_service import send_support_message_to_admins
from app.states.support_state import SupportState

router = Router()


@router.message(F.text == "🆘 Поддержка")
async def support_start(message: Message, state: FSMContext) -> None:
    await state.set_state(SupportState.waiting_for_message)
    await message.answer(
        "Напишите сообщение для поддержки одним сообщением.\n\n"
        "Чтобы отменить, нажмите «↩️ Назад в меню».",
        reply_markup=get_support_keyboard()
    )


@router.message(SupportState.waiting_for_message, F.text == "↩️ Назад в меню")
async def support_cancel(message: Message, state: FSMContext) -> None:
    await state.clear()
    await message.answer(
        "Отправка сообщения отменена. Вы вернулись в главное меню.",
        reply_markup=get_main_menu()
    )


@router.message(SupportState.waiting_for_message, F.text)
async def support_receive_message(message: Message, state: FSMContext) -> None:
    await send_support_message_to_admins(
        user_id=message.from_user.id,
        username=message.from_user.username,
        text=message.text
    )

    await state.clear()
    await message.answer(
        "Сообщение отправлено в поддержку ✅",
        reply_markup=get_main_menu()
    )