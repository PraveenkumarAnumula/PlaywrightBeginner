"""Admin panel: login and room management."""

import re
from collections.abc import Iterator

import pytest
from playwright.sync_api import Page, expect

import config
from pages import AdminLoginPage, AdminRoomsPage
from utils.test_data import Room, unique_room

pytestmark = [pytest.mark.ui]


@pytest.mark.smoke
def test_admin_can_log_in(admin_login_page: AdminLoginPage, page: Page) -> None:
    admin_login_page.login(config.ADMIN_USERNAME, config.ADMIN_PASSWORD)

    expect(page).to_have_url(re.compile(r"/admin/rooms"))
    expect(page.get_by_role("button", name="Logout")).to_be_visible()


def test_wrong_password_is_rejected(
    admin_login_page: AdminLoginPage, page: Page
) -> None:
    admin_login_page.login(config.ADMIN_USERNAME, "wrong-password")

    expect(admin_login_page.error_message).to_be_visible()
    expect(page).not_to_have_url(re.compile(r"/admin/rooms"))


@pytest.mark.parametrize("link_name", ["Rooms", "Report", "Branding", "Messages"])
def test_admin_menu_links(admin_rooms_page: AdminRoomsPage, link_name: str) -> None:
    expect(admin_rooms_page.nav_link(link_name)).to_be_visible()


def test_admin_can_log_out(admin_rooms_page: AdminRoomsPage, page: Page) -> None:
    admin_rooms_page.logout_button.click()

    expect(page.get_by_role("button", name="Login")).to_be_visible()


@pytest.fixture
def new_room(admin_rooms_page: AdminRoomsPage) -> Iterator[Room]:
    """Gives the test a unique room, and deletes it afterwards (teardown)."""
    room = unique_room()
    yield room

    # Cleanup through the API. page.request shares the browser's login cookie.
    request = admin_rooms_page.page.request
    rooms = request.get("/api/room").json()["rooms"]
    for existing in rooms:
        if existing["roomName"] == room.name:
            request.delete(f"/api/room/{existing['roomid']}")


def test_admin_can_create_room(
    admin_rooms_page: AdminRoomsPage, new_room: Room
) -> None:
    admin_rooms_page.create_room(new_room)

    row = admin_rooms_page.row_for(new_room.name)
    expect(row).to_be_visible()
    expect(row).to_contain_text(new_room.type)
    expect(row).to_contain_text(str(new_room.price))
