from sqlalchemy import select

from src.models.bookings import BookingsOrm
from src.repositories.base import BaseRepository
from src.repositories.mappers.mappers import BookingsDataMapper


class BookingsRepository(BaseRepository):
    def __init__(self, session):
        super().__init__(session, BookingsOrm)

    mapper = BookingsDataMapper

    async def get_booked_slot_ids(self, room_id: int, date) -> list[int]:
        query = select(self._model.slot_id).filter_by(room_id=room_id, date=date)
        result = await self._session.execute(query)
        return list(result.scalars().all())