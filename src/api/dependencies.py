from typing import Annotated
from fastapi import Request, HTTPException

from fastapi.params import Depends

from src.database import async_session_maker
from src.schemas.users import Role
from src.services.auth import AuthService
from src.utils.database import DBManager


async def get_db():
    async with DBManager(async_session_maker) as db:
        yield db

DBDep = Annotated[DBManager, Depends(get_db)]


def get_token(request: Request):
    token = request.cookies.get("access_token", None)
    return token


def get_current_payload(token: str = Depends(get_token)):
    if token is None:
        raise HTTPException(status_code=401, detail="Сначала авторизуйтесь")

    payload = AuthService().decode_token(token)
    return payload


PayloadDep = Annotated[dict, Depends(get_current_payload)]


def get_current_user_id(payload: dict = Depends(get_current_payload)):
    return payload["user_id"]


user_idDep = Annotated[int, Depends(get_current_user_id)]


def require_admin(payload: dict = Depends(get_current_payload)):
    if payload.get("role") != Role.ADMIN:
        raise HTTPException(status_code=403, detail="Недостаточно прав")
    return payload


AdminDep = Annotated[dict, Depends(require_admin)]


