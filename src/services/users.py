from src.schemas.users import UserAddSchema, UserPatchSchema
from src.services.base import BaseService
from src.utils.exceptions import UserNotFoundException, ObjectNotFoundException, UserAlreadyExistsException
from sqlalchemy.exc import IntegrityError

class UserService(BaseService):
    def __init__(self, db):
        super().__init__(db)


    async def add_one(self, data: UserAddSchema):


        try:
            added_user = await self._db.users.add_one(data)

            await self._db.commit()
        except IntegrityError:
            raise UserAlreadyExistsException
        return added_user

    async def get_user(self, **filter_by):

        try:
            user = await self._db.users.get_one(**filter_by)
        except ObjectNotFoundException:
            raise UserNotFoundException
        return user



    async def delete_user(self, *filters, **filter_by):
        deleted_user = await self._db.users.delete(*filters, **filter_by)
        await self._db.commit()
        return deleted_user


    async def modify_user(self, data: UserPatchSchema, *filters, **filter_by):

        modified_user = await self._db.users.edit(data, *filters, **filter_by)
        await self._db.commit()
        return modified_user


    async def get_user_with_hash_password(self, email: str):
        try:
            user = await self._db.users.get_user_with_hash_password(email)
        except ObjectNotFoundException:
            raise UserNotFoundException
        return user