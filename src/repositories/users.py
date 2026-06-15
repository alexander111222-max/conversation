from sqlalchemy import select

from src.models.users import UsersOrm
from src.repositories.base import BaseRepository
from src.repositories.mappers.mappers import UsersDataMapper
from src.schemas.users import UserWithHashedPasswordSchema
from src.utils.exceptions import ObjectNotFoundException


class UsersRepository(BaseRepository):
    def __init__(self, session):
        super().__init__(session, UsersOrm)

    mapper = UsersDataMapper

    async def get_user_with_hash_password(self, email: str):
        query = select(self._model).filter_by(email=email)
        obj = await self._session.execute(query)
        model = obj.scalar_one_or_none()

        if model is None:
            raise ObjectNotFoundException

        return UserWithHashedPasswordSchema.model_validate(model, from_attributes=True)


