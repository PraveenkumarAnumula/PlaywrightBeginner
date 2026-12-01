"""API tests: call the backend directly, without a browser.

They're much faster than UI tests, so many teams test business rules here
and keep UI tests for the most important user journeys.
"""

import pytest
from playwright.sync_api import APIRequestContext

import config
from utils.test_data import valid_contact_message

pytestmark = [pytest.mark.api]


@pytest.mark.smoke
def test_get_rooms(api: APIRequestContext) -> None:
    response = api.get("/api/room")

    assert response.status == 200
    rooms = response.json()["rooms"]
    assert len(rooms) > 0
    for room in rooms:
        assert room["roomName"]
        assert room["roomPrice"] > 0


def test_get_branding(api: APIRequestContext) -> None:
    response = api.get("/api/branding")

    assert response.ok
    assert response.json()["name"] == "Shady Meadows B&B"


def test_send_valid_message(api: APIRequestContext) -> None:
    message = valid_contact_message()

    response = api.post(
        "/api/message",
        data={
            "name": message.name,
            "email": message.email,
            "phone": message.phone,
            "subject": message.subject,
            "description": message.message,
        },
    )

    assert response.status == 201  # 201 Created: a new message was stored


def test_send_empty_message_is_rejected(api: APIRequestContext) -> None:
    response = api.post("/api/message", data={})

    assert response.status == 400


def test_login_with_valid_credentials(api: APIRequestContext) -> None:
    response = api.post(
        "/api/auth/login",
        data={"username": config.ADMIN_USERNAME, "password": config.ADMIN_PASSWORD},
    )

    assert response.status == 200
    # The API returns the session token as a cookie, not in the body.
    # The API context stores cookies automatically, like a browser does.
    cookies = {c["name"]: c["value"] for c in api.storage_state()["cookies"]}
    assert cookies.get("token")


def test_login_with_wrong_password(api: APIRequestContext) -> None:
    response = api.post(
        "/api/auth/login",
        data={"username": config.ADMIN_USERNAME, "password": "wrong-password"},
    )

    assert response.status == 403  # Forbidden
