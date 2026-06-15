from src.models.bookings import BookingsOrm
from src.models.rooms import RoomsOrm
from src.models.slots import SlotsOrm
from src.models.users import UsersOrm
from src.repositories.mappers.base import DataMapper
from src.schemas.bookings import BookingSchema
from src.schemas.rooms import RoomSchema
from src.schemas.slots import SlotSchema
from src.schemas.users import UserSchema


class UsersDataMapper(DataMapper):
    schema = UserSchema
    model = UsersOrm


class RoomsDataMapper(DataMapper):
    schema = RoomSchema
    model = RoomsOrm

class BookingsDataMapper(DataMapper):
    schema = BookingSchema
    model = BookingsOrm

class SlotsDataMapper(DataMapper):
    schema = SlotSchema
    model = SlotsOrm