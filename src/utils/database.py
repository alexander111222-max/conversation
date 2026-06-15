from src.repositories.bookings import BookingsRepository
from src.repositories.rooms import RoomsRepository
from src.repositories.slots import SlotsRepository
from src.repositories.users import UsersRepository


class DBManager:

    def __init__(self, session_factory):
        self.session_factory = session_factory

    async def __aenter__(self):
        self.session = self.session_factory()

        self.users = UsersRepository(self.session)
        self.slots = SlotsRepository(self.session)
        self.bookings = BookingsRepository(self.session)
        self.rooms = RoomsRepository(self.session)

        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        await self.session.rollback()
        await self.session.close()


    async def commit(self):
        await self.session.commit()


