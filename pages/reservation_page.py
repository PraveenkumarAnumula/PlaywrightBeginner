"""The room reservation page: /reservation/<room id>?checkin=...&checkout=..."""

from playwright.sync_api import Page

from pages.base_page import BasePage
from utils.test_data import Guest


class ReservationPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.book_heading = page.get_by_role("heading", name="Book This Room")
        self.price_summary = page.get_by_role("heading", name="Price Summary")
        self.reserve_button = page.get_by_role("button", name="Reserve Now")
        self.cancel_button = page.get_by_role("button", name="Cancel")

        # Guest form (appears after the first 'Reserve Now' click)
        self.firstname_input = page.get_by_placeholder("Firstname")
        self.lastname_input = page.get_by_placeholder("Lastname")
        self.email_input = page.get_by_placeholder("Email")
        self.phone_input = page.get_by_placeholder("Phone")
        self.errors = page.locator(".alert-danger")

    def open_room(self, room_id: int, checkin: str, checkout: str) -> "ReservationPage":
        """Dates use the format YYYY-MM-DD."""
        self.page.goto(f"/reservation/{room_id}?checkin={checkin}&checkout={checkout}")
        return self

    def start_reservation(self) -> None:
        """First click on 'Reserve Now' reveals the guest form."""
        self.reserve_button.click()

    def fill_guest(self, guest: Guest) -> None:
        self.firstname_input.fill(guest.firstname)
        self.lastname_input.fill(guest.lastname)
        self.email_input.fill(guest.email)
        self.phone_input.fill(guest.phone)

    def submit(self) -> None:
        self.reserve_button.click()
