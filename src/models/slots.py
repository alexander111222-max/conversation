import typing
from datetime import time

from sqlalchemy.orm import mapped_column, Mapped, relationship

from src.database import Base

if typing.TYPE_CHECKING:
    from src.models.bookings import BookingsOrm

class SlotsOrm(Base):
    __tablename__ = "slots"
    id: Mapped[int] = mapped_column(primary_key=True)
    time_start: Mapped[time]
    time_end: Mapped[time]

    bookings: Mapped[list["BookingsOrm"]] = relationship(back_populates="slot")

