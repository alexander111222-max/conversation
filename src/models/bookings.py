import typing
from datetime import date

from sqlalchemy import ForeignKey
from sqlalchemy.orm import mapped_column, Mapped, relationship

from src.database import Base

if typing.TYPE_CHECKING:
    from src.models.rooms import RoomsOrm
    from src.models.users import UsersOrm
    from src.models.slots import SlotsOrm

class BookingsOrm(Base):
    __tablename__ = "bookings"
    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"))
    room_id: Mapped[int] = mapped_column(ForeignKey("rooms.id", ondelete="CASCADE"))
    slot_id: Mapped[int] = mapped_column(ForeignKey("slots.id", ondelete="CASCADE"))
    date: Mapped[date]

    user: Mapped["UsersOrm"] = relationship(back_populates="bookings")
    room: Mapped["RoomsOrm"] = relationship(back_populates="bookings")
    slot: Mapped["SlotsOrm"] = relationship(back_populates="bookings")