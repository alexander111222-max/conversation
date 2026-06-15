from fastapi import APIRouter, HTTPException
import logging

from src.api.dependencies import DBDep, user_idDep, AdminDep
from src.schemas.rooms import RoomAddRequestSchema, RoomPatchRequestSchema
from src.services.rooms import RoomsService
from src.utils.exceptions import RoomNotFoundException

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/rooms", tags=["rooms"])


@router.get(
    "",
    summary="Список всех комнат",
    description="Возвращает список всех доступных комнат.",
)
async def get_rooms(db: DBDep, user_id: user_idDep):
    rooms = await RoomsService(db).get_all_rooms()
    return {"rooms": rooms}


@router.get(
    "/{room_id}",
    summary="Получить комнату по id",
    description="Возвращает информацию о конкретной комнате.",
    responses={
        404: {"description": "Комната не найдена"},
    },
)
async def get_room(room_id: int, db: DBDep, user_id: user_idDep):
    try:
        room = await RoomsService(db).get_room(id=room_id)
    except RoomNotFoundException:
        logger.warning(f"Комната {room_id} не найдена (запрос пользователя {user_id})")
        raise HTTPException(status_code=404, detail="Комната не найдена")
    return {"room": room}


@router.post(
    "",
    summary="Создать комнату",
    description="Создаёт новую комнату. Доступно только администраторам.",
)
async def add_room(data: RoomAddRequestSchema, db: DBDep, admin: AdminDep):
    added_room = await RoomsService(db).add_one(data)
    logger.info(f"Создана комната {data.title}")
    return {"added_room": added_room}


@router.patch(
    "/{room_id}",
    summary="Изменить комнату",
    description="Частично обновляет данные комнаты по id. Доступно только администраторам.",
    responses={
        404: {"description": "Комната не найдена"},
    },
)
async def patch_room(room_id: int, data: RoomPatchRequestSchema, db: DBDep, admin: AdminDep):
    try:
        modified_room = await RoomsService(db).modify_room(data, id=room_id)
    except RoomNotFoundException:
        logger.warning(f"Попытка изменить несуществующую комнату {room_id}")
        raise HTTPException(status_code=404, detail="Комната не найдена")
    logger.info(f"Изменена комната {room_id}")
    return {"modified_room": modified_room}


@router.delete(
    "/{room_id}",
    summary="Удалить комнату",
    description="Удаляет комнату по id. Доступно только администраторам.",
    responses={
        404: {"description": "Комната не найдена"},
    },
)
async def delete_room(room_id: int, db: DBDep, admin: AdminDep):
    try:
        await RoomsService(db).delete_room(id=room_id)
    except RoomNotFoundException:
        logger.warning(f"Попытка удалить несуществующую комнату {room_id}")
        raise HTTPException(status_code=404, detail="Комната не найдена")
    logger.info(f"Удалена комната {room_id}")
    return {"status": "ok"}