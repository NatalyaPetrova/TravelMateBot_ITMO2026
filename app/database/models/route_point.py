from sqlalchemy import ForeignKey, Integer, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column

from app.database.base import Base


class RoutePoint(Base):
    __tablename__ = "route_points"

    __table_args__ = (
        UniqueConstraint("route_id", "order_number", name="uq_route_order_number"),
    )

    route_point_id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    route_id: Mapped[int] = mapped_column(ForeignKey("routes.route_id"), nullable=False)
    place_id: Mapped[int] = mapped_column(ForeignKey("places.place_id"), nullable=False)
    order_number: Mapped[int] = mapped_column(Integer, nullable=False)