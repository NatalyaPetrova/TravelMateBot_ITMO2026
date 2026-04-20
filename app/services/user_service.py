from datetime import datetime

from sqlalchemy import select

from app.database.models.user import User
from app.database.session import async_session_maker


async def create_or_update_user(telegram_id: int, username: str | None) -> User:
    async with async_session_maker() as session:
        result = await session.execute(
            select(User).where(User.telegram_id == telegram_id)
        )
        user = result.scalar_one_or_none()

        if user is None:
            user = User(
                telegram_id=telegram_id,
                username=username,
                created_at=datetime.utcnow(),
                last_activity=datetime.utcnow()
            )
            session.add(user)
        else:
            user.username = username
            user.last_activity = datetime.utcnow()

        await session.commit()
        await session.refresh(user)
        return user