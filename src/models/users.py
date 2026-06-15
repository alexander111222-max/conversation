import typing
from enum import Enum
from sqlalchemy import Enum as SqlEnum
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.database import Base

if typing.TYPE_CHECKING:
    from src.models.bookings import BookingsOrm


class Role(str, Enum):
    ADMIN = "admin"
    EMPLOYEE = "employee"



class UsersOrm(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    surname: Mapped[str]
    age: Mapped[int]
    phone: Mapped[str]
    email: Mapped[str] = mapped_column(unique=True)
    hashed_password: Mapped[str]
    role: Mapped[Role] = mapped_column(
        SqlEnum(Role, values_callable=lambda x: [e.value for e in x])
    )

    bookings: Mapped[list["BookingsOrm"]] = relationship(back_populates="user")



