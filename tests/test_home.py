"""Smoke tests: does the home page load with its main content?"""

import re

import pytest
from playwright.sync_api import Page, expect

from pages import HomePage

pytestmark = [pytest.mark.ui]


@pytest.mark.smoke
def test_home_page_shows_welcome(home_page: HomePage, page: Page) -> None:
    expect(page).to_have_title("Restful-booker-platform demo")
    expect(home_page.welcome_heading).to_be_visible()


@pytest.mark.smoke
def test_home_page_lists_rooms(home_page: HomePage) -> None:
    expect(home_page.rooms_heading).to_be_visible()
    # At least one room card is shown (the demo data has a few)
    expect(home_page.room_cards.first).to_be_visible()


@pytest.mark.parametrize(
    "link_name", ["Rooms", "Booking", "Amenities", "Location", "Contact", "Admin"]
)
def test_navigation_links_are_visible(home_page: HomePage, link_name: str) -> None:
    expect(home_page.nav_link(link_name)).to_be_visible()


def test_admin_link_opens_login_page(home_page: HomePage, page: Page) -> None:
    home_page.admin_link.click()
    expect(page).to_have_url(re.compile(r"/admin$"))
    expect(page.get_by_role("heading", name="Login")).to_be_visible()


def test_book_now_opens_reservation_page(home_page: HomePage, page: Page) -> None:
    home_page.book_now_link("Double").click()
    expect(page).to_have_url(re.compile(r"/reservation/\d+"))
    expect(page.get_by_role("heading", name="Book This Room")).to_be_visible()
