import typing

from sqlalchemy import ForeignKey
from sqlalchemy.orm import mapped_column, Mapped, relationship

from src.database import Base


if typing.TYPE_CHECKING:
    from src.models.bookings import BookingsOrm

class RoomsOrm(Base):
    __tablename__ = "rooms"
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str]
    price: Mapped[int]
    capacity: Mapped[int]

    bookings: Mapped[list["BookingsOrm"]] = relationship(back_populates="room")


