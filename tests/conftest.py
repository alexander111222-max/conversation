import json
from typing import AsyncGenerator, Any

import pytest
from httpx import AsyncClient, ASGITransport

from src.api.dependencies import get_db
from src.config import settings
from src.database import engine_null_pool, Base, async_session_maker_null_pool
from src.main import app
from src.schemas.rooms import RoomAddSchema
from src.schemas.slots import SlotAddSchema
from src.utils.database import DBManager

transport = ASGITransport(app=app)


@pytest.fixture(scope="session", autouse=True)
async def check_mode():
    assert settings.MODE == "TEST"


async def get_db_null_pull():
    async with DBManager(async_session_maker_null_pool) as db:
        yield db


app.dependency_overrides[get_db] = get_db_null_pull


@pytest.fixture(scope="session", autouse=True)
async def setup_database(check_mode):
    async with engine_null_pool.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
        await conn.run_sync(Base.metadata.create_all)


@pytest.fixture(scope="function")
async def db(setup_database) -> AsyncGenerator:
    async with DBManager(session_factory=async_session_maker_null_pool) as db:
        yield db


@pytest.fixture(scope="session", autouse=True)
async def fill_database(setup_database):
    with open("tests/mock_rooms.json", "r", encoding="utf-8") as file:
        data_rooms = json.load(file)

    with open("tests/mock_slots.json", "r", encoding="utf-8") as file:
        data_slots = json.load(file)

    async with DBManager(session_factory=async_session_maker_null_pool) as db_:
        for room in data_rooms:
            await db_.rooms.add_one(RoomAddSchema(**room))

        for slot in data_slots:
            await db_.slots.add_one(SlotAddSchema(**slot))

        await db_.commit()


@pytest.fixture(scope="session")
async def ac() -> AsyncGenerator[Any, Any]:
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        yield ac


@pytest.fixture(scope="session", autouse=True)
async def create_client(ac, fill_database):
    await ac.post(
        "/auth/register",
        json={
            "name": "Alex",
            "surname": "Kuz",
            "age": 25,
            "phone": "+79991234567",
            "email": "shurak26@bk.ru",
            "password": "12345",
        },
    )


@pytest.fixture(scope="session")
async def authenticated_ac(ac, create_client) -> AsyncGenerator[AsyncClient, Any]:
    response = await ac.post(
        "/auth/login", json={"email": "shurak26@bk.ru", "password": "12345"}
    )

    set_cookie = response.headers.get("set-cookie")
    assert set_cookie is not None, "Server did not set cookie!"

    import re

    token_match = re.search(r"access_token=([^;]+);", set_cookie)
    assert token_match, "access_token not found in Set-Cookie!"
    token = token_match.group(1)
    ac.cookies.set("access_token", token)

    yield ac


@pytest.fixture(scope="session")
async def admin_ac(ac) -> AsyncGenerator[AsyncClient, Any]:
    from src.schemas.users import Role
    from sqlalchemy import update
    from src.models.users import UsersOrm

    await ac.post(
        "/auth/register",
        json={
            "name": "Admin",
            "surname": "Adminov",
            "age": 30,
            "phone": "+70000000000",
            "email": "admin@bk.ru",
            "password": "admin123",
        },
    )
    async with DBManager(session_factory=async_session_maker_null_pool) as db_session:
        await db_session.session.execute(
            update(UsersOrm).where(UsersOrm.email == "admin@bk.ru").values(role=Role.ADMIN)
        )
        await db_session.commit()

    async with AsyncClient(transport=transport, base_url="http://test") as admin_client:
        response = await admin_client.post(
            "/auth/login", json={"email": "admin@bk.ru", "password": "admin123"}
        )

        set_cookie = response.headers.get("set-cookie")
        assert set_cookie is not None

        import re

        token_match = re.search(r"access_token=([^;]+);", set_cookie)
        token = token_match.group(1)
        admin_client.cookies.set("access_token", token)

        yield admin_client