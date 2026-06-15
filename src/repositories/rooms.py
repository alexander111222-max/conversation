from sqlalchemy import select
from sqlalchemy.orm import selectinload

from src.models.rooms import RoomsOrm
from src.repositories.base import BaseRepository
from src.repositories.mappers.mappers import RoomsDataMapper
from src.utils.exceptions import ObjectNotFoundException


class RoomsRepository(BaseRepository):
    mapper = RoomsDataMapper

    def __init__(self, session):
        super().__init__(session, RoomsOrm)

    async def get_room_with_slots(self, room_id: int):
        query = (
            select(self._model)
            .options(selectinload(self._model.slots))
            .filter_by(id=room_id)
        )
        result = await self._session.execute(query)
        model = result.scalar_one_or_none()

        if model is None:
            raise ObjectNotFoundException

        return model
