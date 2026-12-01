"""Shared fixtures. pytest finds this file automatically.

Fixtures from pytest-playwright you get for free:
    page, context, browser, playwright, base_url
"""

from collections.abc import Iterator

import pytest
from playwright.sync_api import APIRequestContext, Page, Playwright, expect

import config
from pages import AdminLoginPage, AdminRoomsPage, HomePage, ReservationPage

# Fail assertions after 10s instead of the default 5s (the demo site can be slow)
expect.set_options(timeout=10_000)


# ---------- Page objects ----------


@pytest.fixture
def home_page(page: Page) -> HomePage:
    home = HomePage(page)
    home.open()
    return home


@pytest.fixture
def reservation_page(page: Page) -> ReservationPage:
    return ReservationPage(page)


@pytest.fixture
def admin_login_page(page: Page) -> AdminLoginPage:
    login = AdminLoginPage(page)
    login.open()
    return login


@pytest.fixture
def admin_rooms_page(admin_login_page: AdminLoginPage) -> AdminRoomsPage:
    """Logs in as admin first, then returns the rooms page."""
    admin_login_page.login(config.ADMIN_USERNAME, config.ADMIN_PASSWORD)
    rooms = AdminRoomsPage(admin_login_page.page)
    expect(rooms.logout_button).to_be_visible()
    return rooms


# ---------- API (no browser) ----------


@pytest.fixture
def api(playwright: Playwright, base_url: str) -> Iterator[APIRequestContext]:
    """An HTTP client for calling the REST API directly."""
    context = playwright.request.new_context(base_url=base_url)
    yield context
    context.dispose()
