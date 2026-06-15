from datetime import date

from pydantic import BaseModel


class BookingAddRequestSchema(BaseModel):
    room_id: int
    slot_id: int
    date: date


class BookingAddSchema(BookingAddRequestSchema):
    user_id: int


class BookingSchema(BaseModel):
    id: int
    user_id: int
    room_id: int
    slot_id: int
    date: date

    class Config:
        from_attributes = True