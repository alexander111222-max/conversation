from src.services.auth import AuthService


def test_create_token():
    data = {"user_id": 1, "role": "employee"}

    token = AuthService().create_token(data)

    assert token
    assert isinstance(token, str)


def test_hash_password():
    password = "password123"
    hashed_password = AuthService().get_password_hash(password)
    assert hashed_password
    assert isinstance(hashed_password, str)

