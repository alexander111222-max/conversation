from datetime import date

from src.schemas.bookings import BookingAddSchema, BookingSchema
from src.utils.database import DBManager


async def test_booking_crud(db: DBManager):
    user_id = (await db.users.get_all())[0].id
    room_id = (await db.rooms.get_all())[0].id
    slot_id = (await db.slots.get_all())[0].id

    booking_data = BookingAddSchema(
        user_id=user_id,
        room_id=room_id,
        slot_id=slot_id,
        date=date(year=2026, month=8, day=10),
    )

    # создать бронь
    new_booking: BookingSchema = await db.bookings.add_one(booking_data)
    await db.commit()

    # получить эту бронь и убедиться что она есть
    booking: BookingSchema | None = await db.bookings.get_one_or_none(id=new_booking.id)
    assert booking
    assert booking.id == new_booking.id
    assert booking.room_id == new_booking.room_id
    assert booking.user_id == new_booking.user_id
    assert booking.slot_id == new_booking.slot_id

    # удалить бронь
    await db.bookings.delete(id=new_booking.id)
    await db.commit()

    deleted_booking: BookingSchema | None = await db.bookings.get_one_or_none(id=new_booking.id)
    assert not deleted_booking