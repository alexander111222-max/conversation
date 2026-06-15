from src.models.slots import SlotsOrm
from src.repositories.base import BaseRepository
from src.repositories.mappers.mappers import SlotsDataMapper


class SlotsRepository(BaseRepository):
    def __init__(self, session):
        super().__init__(session, SlotsOrm)


    mapper = SlotsDataMapper