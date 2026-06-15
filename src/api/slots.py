from fastapi import APIRouter, HTTPException
import logging

from src.api.dependencies import DBDep, user_idDep, AdminDep
from src.schemas.slots import SlotAddRequestSchema
from src.services.slots import SlotsService
from src.utils.exceptions import SlotNotFoundException

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/slots", tags=["slots"])


@router.get(
    "",
    summary="Список всех слотов",
    description="Возвращает список всех временных слотов.",
)
async def get_slots(db: DBDep, user_id: user_idDep):
    slots = await SlotsService(db).get_all_slots()
    return {"slots": slots}


@router.post(
    "",
    summary="Создать слот",
    description="Создаёт новый временной слот. Доступно только администраторам.",
)
async def add_slot(data: SlotAddRequestSchema, db: DBDep, admin: AdminDep):
    added_slot = await SlotsService(db).add_one(data)
    logger.info(f"Создан слот {data.time_start}-{data.time_end}")
    return {"added_slot": added_slot}


@router.delete(
    "/{slot_id}",
    summary="Удалить слот",
    description="Удаляет временной слот по id. Доступно только администраторам.",
    responses={
        404: {"description": "Слот не найден"},
    },
)
async def delete_slot(slot_id: int, db: DBDep, admin: AdminDep):
    try:
        await SlotsService(db).delete_slot(id=slot_id)
    except SlotNotFoundException:
        logger.warning(f"Попытка удалить несуществующий слот {slot_id}")
        raise HTTPException(status_code=404, detail="Слот не найден")
    logger.info(f"Удалён слот {slot_id}")
    return {"status": "ok"}