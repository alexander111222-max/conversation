import pytest
from httpx import AsyncClient


@pytest.mark.parametrize(
    "email_reg, password_reg, age_reg, reg_status, email_login, password_login, login_status",
    [
        ("petya@mail.ru", "12345", 25, 200, "petya@mail.ru", "12345", 200),
        ("petya@mail.ru", "12345", 25, 409, "vasya@mail.ru", "12345", 400),
        ("petya@mail.ru", "12345", 25, 409, "petya@mail.ru", "wrongpass", 401),
    ],
)
async def test_user_registration_login_logout(
    email_reg,
    password_reg,
    age_reg,
    reg_status,
    email_login,
    password_login,
    login_status,
    ac: AsyncClient,
):
    # registration
    response_reg = await ac.post(
        "/auth/register",
        json={
            "name": "Petya",
            "surname": "Ivanov",
            "age": age_reg,
            "phone": "+79991234567",
            "email": email_reg,
            "password": password_reg,
        },
    )
    assert response_reg.status_code == reg_status

    # login
    response_login = await ac.post(
        "/auth/login", json={"email": email_login, "password": password_login}
    )
    assert response_login.status_code == login_status

    if login_status == 200:
        set_cookie = response_login.headers.get("set-cookie")
        assert set_cookie is not None
        assert "access_token" in set_cookie

        # logout
        response_logout = await ac.post("/auth/logout")
        assert response_logout.status_code == 200
        assert response_logout.json()["Logout"] == "Ok"