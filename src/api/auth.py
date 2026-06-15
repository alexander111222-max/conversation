import logging
from fastapi import APIRouter, HTTPException
from fastapi import Response

from src.api.dependencies import DBDep
from src.models.users import Role
from src.schemas.users import UserAddRequestSchema, UserLoginSchema, UserAddSchema, UserSchema
from src.services.auth import AuthService
from src.services.users import UserService
from src.utils.exceptions import UserNotFoundException, UserAlreadyExistsException

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/auth", tags=["auth"])


@router.post(
    "/register",
    summary="Регистрация нового пользователя",
    description="Создаёт нового пользователя с ролью EMPLOYEE. "
                 "Пароль сохраняется в виде хэша.",
    responses={
        409: {"description": "Пользователь с таким email уже существует"},
    },
)
async def register(data: UserAddRequestSchema, db: DBDep):
    hashed_password = AuthService().get_password_hash(data.password)
    payload = data.model_dump(exclude={"password"})

    new_user = UserAddSchema(**payload, hashed_password=hashed_password, role=Role.EMPLOYEE)
    logger.info(f"Зарегистрирован пользователь с email {data.email}")
    try:
        added_user: UserSchema = await UserService(db).add_one(new_user)
    except UserAlreadyExistsException:
        raise HTTPException(status_code=409, detail="Такой пользователь уже существует")

    return {"added_user": added_user}


@router.post(
    "/login",
    summary="Аутентификация пользователя",
    description="Проверяет email и пароль. При успехе устанавливает cookie "
                 "`access_token` с JWT-токеном, содержащим id пользователя и роль.",
    responses={
        400: {"description": "Пользователь с таким email не найден"},
        401: {"description": "Неверный email или пароль"},
    },
)
async def login(data: UserLoginSchema, response: Response, db: DBDep):
    try:
        ex_user = await UserService(db).get_user_with_hash_password(email=data.email)

    except UserNotFoundException:
        logger.debug(f"Неудачный вход юзера с email {data.email}, такого email не существует")
        raise HTTPException(status_code=400, detail="Пользователь не найден или неверный пароль")

    if not AuthService().verify_password(data.password, ex_user.hashed_password):
        raise HTTPException(
            status_code=401,
            detail="Неверный email или пароль"
        )

    access_token = AuthService().create_token({"user_id": ex_user.id, "role": ex_user.role.value})

    response.set_cookie("access_token", access_token)
    logger.info(f"Логин пользователя с email {data.email}")
    return {"access_token": access_token, "token_type": "bearer"}


@router.post(
    "/logout",
    summary="Выход пользователя",
    description="Удаляет cookie `access_token`, завершая текущую сессию.",
)
async def logout(response: Response):
    response.delete_cookie("access_token")
    logger.info(f"Выполнен выход пользователя")
    return {"Logout": "Ok"}