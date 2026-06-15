from datetime import date as date_type

from src.models.users import Role
from src.schemas.bookings import BookingAddSchema
from src.services.base import BaseService
from src.utils.exceptions import (
    ObjectNotFoundException,
    BookingNotFoundException,
    SlotAlreadyBookedException,
    ForbiddenException,
    RoomNotFoundException,
    SlotNotFoundException,
)


class BookingsService(BaseService):
    def __init__(self, db):
        super().__init__(db)

    async def add_one(self, data: BookingAddSchema):
        try:
            await self._db.rooms.get_one(id=data.room_id)
        except ObjectNotFoundException:
            raise RoomNotFoundException

        try:
            await self._db.slots.get_one(id=data.slot_id)
        except ObjectNotFoundException:
            raise SlotNotFoundException

        existing = await self._db.bookings.get_filter_by(
            room_id=data.room_id, slot_id=data.slot_id, date=data.date
        )
        if existing:
            raise SlotAlreadyBookedException

        added_booking = await self._db.bookings.add_one(data)
        await self._db.commit()
        return added_booking

    async def get_my_bookings(self, user_id: int):
        return await self._db.bookings.get_filter_by(user_id=user_id)

    async def get_all_bookings(self):
        return await self._db.bookings.get_all()

    async def cancel_booking(self, booking_id: int, user_id: int, role: str):
        try:
            booking = await self._db.bookings.get_one(id=booking_id)
        except ObjectNotFoundException:
            raise BookingNotFoundException

        if role != "admin" and booking.user_id != user_id:
            raise ForbiddenException

        deleted_booking = await self._db.bookings.delete(id=booking_id)
        await self._db.commit()
        return deleted_booking

    async def get_availability(self, room_id: int, date: date_type):
        try:
            await self._db.rooms.get_one(id=room_id)
        except ObjectNotFoundException:
            raise RoomNotFoundException

        all_slots = await self._db.slots.get_all()
        booked_ids = await self._db.bookings.get_booked_slot_ids(room_id=room_id, date=date)

        return [
            {**slot.model_dump(), "is_available": slot.id not in booked_ids}
            for slot in all_slots
        ]