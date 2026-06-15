import pytest

@pytest.mark.parametrize("room_id, slot_id, date, status_code",
                         [
                             (2, 3, '2026-07-07', 200),
                             (2, 3,'2026-07-07', 409)
                         ])
async def test_add_booking_api(room_id, slot_id, date, status_code, authenticated_ac):

    response = await authenticated_ac.post(url="/bookings", json={
        "room_id": room_id,
        "slot_id": slot_id,
        "date": date
    })
    assert response.status_code == status_code

    if response.status_code == 200:
        data = response.json()
        assert isinstance(data, dict)
        assert data["added_booking"]



async def test_get_my_bookings(authenticated_ac):
    response = await authenticated_ac.get(url="/bookings/my")
    assert response.status_code == 200

    data = response.json()
    assert isinstance(data, dict)
    assert "bookings" in data
    assert isinstance(data["bookings"], list)
    assert len(data["bookings"]) > 0

    booking = data["bookings"][0]
    assert "room_id" in booking
    assert "slot_id" in booking
    assert "date" in booking



async def test_get_availability(authenticated_ac):
    response = await authenticated_ac.get(
        url="/bookings/availability",
        params={"room_id": 2, "date": "2026-07-07"},
    )
    assert response.status_code == 200

    data = response.json()
    assert isinstance(data, dict)
    assert "availability" in data
    assert isinstance(data["availability"], list)
    assert len(data["availability"]) > 0

    for slot in data["availability"]:
        assert "id" in slot
        assert "time_start" in slot
        assert "time_end" in slot
        assert "is_available" in slot
        assert isinstance(slot["is_available"], bool)

    # слот 3 был забронирован в test_add_booking_api на эту же дату, комнату
    booked_slot = next((s for s in data["availability"] if s["id"] == 3), None)
    assert booked_slot is not None
    assert booked_slot["is_available"] is False

async def test_admin_can_cancel_others_booking(authenticated_ac, admin_ac):
    # обычный юзер создаёт бронь
    response = await authenticated_ac.post(
        url="/bookings",
        json={"room_id": 2, "slot_id": 4, "date": "2026-07-08"},
    )
    assert response.status_code == 200
    booking_id = response.json()["added_booking"]["id"]

    # админ отменяет чужую бронь
    response = await admin_ac.delete(url=f"/bookings/{booking_id}")
    assert response.status_code == 200

    response = await authenticated_ac.get(url="/bookings/my")
    bookings = response.json()["bookings"]
    assert not any(b["id"] == booking_id for b in bookings)


async def test_employee_cannot_cancel_others_booking(authenticated_ac, admin_ac):
    # админ создаёт свою бронь
    response = await admin_ac.post(
        url="/bookings",
        json={"room_id": 2, "slot_id": 4, "date": "2026-07-09"},
    )
    assert response.status_code == 200
    booking_id = response.json()["added_booking"]["id"]

    # дефолт юзер пытается отменить чужую бронь
    response = await authenticated_ac.delete(url=f"/bookings/{booking_id}")
    assert response.status_code == 403