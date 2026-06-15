from src.schemas.rooms import RoomAddSchema, RoomPatchRequestSchema
from src.services.base import BaseService
from src.utils.exceptions import RoomNotFoundException, ObjectNotFoundException


class RoomsService(BaseService):
    def __init__(self, db):
        super().__init__(db)

    async def add_one(self, data: RoomAddSchema):
        added_room = await self._db.rooms.add_one(data)
        await self._db.commit()
        return added_room

    async def get_room(self, **filter_by):
        try:
            room = await self._db.rooms.get_one(**filter_by)
        except ObjectNotFoundException:
            raise RoomNotFoundException
        return room

    async def get_all_rooms(self):
        return await self._db.rooms.get_all()

    async def delete_room(self, *filters, **filter_by):
        try:
            await self._db.rooms.get_one(*filters, **filter_by)
        except ObjectNotFoundException:
            raise RoomNotFoundException

        deleted_room = await self._db.rooms.delete(*filters, **filter_by)
        await self._db.commit()
        return deleted_room

    async def modify_room(self, data: RoomPatchRequestSchema, *filters, **filter_by):
        try:
            await self._db.rooms.get_one(*filters, **filter_by)
        except ObjectNotFoundException:
            raise RoomNotFoundException

        modified_room = await self._db.rooms.edit(data, *filters, **filter_by)
        await self._db.commit()
        return modified_room