from datetime import date
from fastapi import APIRouter, HTTPException
import logging

from src.api.dependencies import DBDep, user_idDep, PayloadDep
from src.schemas.bookings import BookingAddRequestSchema, BookingAddSchema
from src.services.bookings import BookingsService
from src.utils.exceptions import (
    BookingNotFoundException,
    SlotAlreadyBookedException,
    ForbiddenException,
    RoomNotFoundException,
    SlotNotFoundException,
)

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/bookings", tags=["bookings"])


@router.get(
    "/availability",
    summary="Доступность слотов на дату",
    description="Возвращает список слотов комнаты на указанную дату с отметкой, "
                 "какие из них свободны и какие уже забронированы.",
    responses={
        404: {"description": "Комната не найдена"},
    },
)
async def get_availability(room_id: int, date: date, db: DBDep, user_id: user_idDep):
    try:
        availability = await BookingsService(db).get_availability(room_id=room_id, date=date)
    except RoomNotFoundException:
        logger.warning(f"Комната {room_id} не найдена (запрос пользователя {user_id})")
        raise HTTPException(status_code=404, detail="Комната не найдена")

    return {"availability": availability}


@router.get(
    "/my",
    summary="Мои бронирования",
    description="Возвращает список всех бронирований текущего авторизованного пользователя.",
)
async def get_my_bookings(db: DBDep, user_id: user_idDep):
    bookings = await BookingsService(db).get_my_bookings(user_id=user_id)
    return {"bookings": bookings}


@router.post(
    "",
    summary="Создать бронирование",
    description="Создаёт бронь слота для текущего пользователя. "
                 "Если слот уже занят, возвращается ошибка 409.",
    responses={
        404: {"description": "Комната или слот не найдены"},
        409: {"description": "Слот уже забронирован"},
    },
)
async def add_booking(data: BookingAddRequestSchema, db: DBDep, user_id: user_idDep):
    booking_data = BookingAddSchema(**data.model_dump(), user_id=user_id)

    try:
        added_booking = await BookingsService(db).add_one(booking_data)
    except RoomNotFoundException:
        logger.warning(f"Попытка бронирования несуществующей комнаты пользователем {user_id}: {booking_data}")
        raise HTTPException(status_code=404, detail="Комната не найдена")
    except SlotNotFoundException:
        logger.warning(f"Попытка бронирования несуществующего слота пользователем {user_id}: {booking_data}")
        raise HTTPException(status_code=404, detail="Слот не найден")
    except SlotAlreadyBookedException:
        logger.warning(f"Попытка повторного бронирования слота пользователем {user_id}: {booking_data}")
        raise HTTPException(status_code=409, detail="Слот уже забронирован")

    logger.info(f"Создана бронь пользователем {user_id}")
    return {"added_booking": added_booking}


@router.delete(
    "/{booking_id}",
    summary="Отменить бронирование",
    description="Отменяет бронирование по id. Пользователь может отменить только свою бронь, "
                 "администратор — любую.",
    responses={
        403: {"description": "Нельзя отменить чужую бронь"},
        404: {"description": "Бронирование не найдено"},
    },
)
async def cancel_booking(booking_id: int, db: DBDep, payload: PayloadDep):
    try:
        await BookingsService(db).cancel_booking(
            booking_id=booking_id, user_id=payload["user_id"], role=payload["role"]
        )
    except BookingNotFoundException:
        logger.warning(f"Бронирование {booking_id} не найдено (пользователь {payload['user_id']})")
        raise HTTPException(status_code=404, detail="Бронирование не найдено")
    except ForbiddenException:
        logger.warning(
            f"Пользователь {payload['user_id']} попытался отменить чужую бронь {booking_id}"
        )
        raise HTTPException(status_code=403, detail="Нельзя отменить чужую бронь")

    logger.info(f"Отменена бронь {booking_id} пользователем {payload['user_id']}")
    return {"status": "ok"}