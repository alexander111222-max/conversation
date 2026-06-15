from src.services.auth import AuthService


def test_test_create_and_decode_token():
    data = {"user_id": 1, "role": "employee"}

    token = AuthService().create_token(data)

    assert token
    assert isinstance(token, str)

    payload = AuthService().decode_token(token)

    assert payload
    assert payload["user_id"] == data["user_id"]

def test_hash_and_verify_password():
    password = "password123"
    hashed_password = AuthService().get_password_hash(password)
    assert hashed_password
    assert AuthService().verify_password(password, hashed_password)
