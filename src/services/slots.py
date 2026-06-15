from src.schemas.slots import SlotAddSchema
from src.services.base import BaseService
from src.utils.exceptions import SlotNotFoundException, ObjectNotFoundException


class SlotsService(BaseService):
    def __init__(self, db):
        super().__init__(db)

    async def add_one(self, data: SlotAddSchema):
        added_slot = await self._db.slots.add_one(data)
        await self._db.commit()
        return added_slot

    async def get_slot(self, **filter_by):
        try:
            slot = await self._db.slots.get_one(**filter_by)
        except ObjectNotFoundException:
            raise SlotNotFoundException
        return slot

    async def get_all_slots(self):
        return await self._db.slots.get_all()

    async def delete_slot(self, *filters, **filter_by):
        try:
            await self._db.slots.get_one(*filters, **filter_by)
        except ObjectNotFoundException:
            raise SlotNotFoundException

        deleted_slot = await self._db.slots.delete(*filters, **filter_by)
        await self._db.commit()
        return deleted_slot