from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column

from app.database.base import Base


class Visit(Base):
    __tablename__ = "visits"
    __table_args__ = (
        UniqueConstraint("user_id", "place_id", name="uq_user_place_visit"),
    )

    visit_id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.user_id"), nullable=False)
    place_id: Mapped[int] = mapped_column(ForeignKey("places.place_id"), nullable=False)
    visited_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)