from conftest import EVENT_ID, book


def test_booking_rejects_more_than_ten_seats(client):
    response = book(client, list(range(1, 12)))

    assert response.status_code == 400
    assert "at most 10 seats" in response.json["error"]


def test_conflicting_booking_does_not_hold_other_seats(client):
    assert book(client, [1]).status_code == 201

    response = book(client, [1, 2], email="second@example.com")
    assert response.status_code == 409

    availability = client.get(
        f"/api/v1/events/{EVENT_ID}/availability"
    ).json

    assert availability["available_seats"] == 9
    assert book(client, [2], email="third@example.com").status_code == 201


def test_booking_normalizes_customer_email(client):
    response = book(client, [3], email="  TEST@EXAMPLE.COM  ")

    assert response.status_code == 201
    assert response.json["customer_email"] == "test@example.com"
