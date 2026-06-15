from src.schemas.rooms import RoomAddSchema, RoomPatchRequestSchema
from src.utils.database import DBManager


async def test_add_rooms(db: DBManager):
    data = RoomAddSchema(title="Комната C", price=2000, capacity=12)
    added_room = await db.rooms.add_one(data)
    await db.commit()
    assert added_room


async def test_room_crud(db: DBManager):
    # создать
    data = RoomAddSchema(title="Комната D", price=1500, capacity=6)
    added_room = await db.rooms.add_one(data)
    await db.commit()
    assert added_room.title == "Комната D"

    # получить
    room = await db.rooms.get_one_or_none(id=added_room.id)
    assert room
    assert room.id == added_room.id
    assert room.title == "Комната D"

    # обновить
    update_data = RoomPatchRequestSchema(title="Комната D обновлённая", capacity=10)
    await db.rooms.edit(update_data, id=added_room.id)
    await db.commit()

    updated_room = await db.rooms.get_one_or_none(id=added_room.id)
    assert updated_room
    assert updated_room.title == "Комната D обновлённая"
    assert updated_room.capacity == 10
    assert updated_room.price == 1500

    # удалить
    await db.rooms.delete(id=added_room.id)
    await db.commit()

    deleted_room = await db.rooms.get_one_or_none(id=added_room.id)
    assert not deleted_room