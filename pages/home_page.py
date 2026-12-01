"""The public home page: hero banner, rooms list, and the contact form."""

from playwright.sync_api import Locator, Page

from pages.base_page import BasePage
from utils.test_data import ContactMessage


class HomePage(BasePage):
    PATH = "/"

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        # --- Locators: prefer role / label / test-id over CSS classes ---
        self.welcome_heading = page.get_by_role(
            "heading", name="Welcome to Shady Meadows"
        )
        self.rooms_heading = page.get_by_role("heading", name="Our Rooms")
        self.room_cards = page.locator("#rooms .room-card")
        # exact=True: the footer also has an "Admin panel" link. Without it,
        # Playwright's strict mode fails because two elements match.
        self.admin_link = page.get_by_role("link", name="Admin", exact=True)

        # Contact form (these inputs have data-testid attributes)
        self.contact_section = page.locator("#contact")
        self.name_input = page.get_by_test_id("ContactName")
        self.email_input = page.get_by_test_id("ContactEmail")
        self.phone_input = page.get_by_test_id("ContactPhone")
        self.subject_input = page.get_by_test_id("ContactSubject")
        self.message_input = page.get_by_test_id("ContactDescription")
        self.submit_button = self.contact_section.get_by_role("button", name="Submit")
        self.contact_errors = self.contact_section.locator(".alert-danger")

    # --- Actions ---
    def nav_link(self, name: str) -> Locator:
        return self.page.get_by_role("navigation").get_by_role(
            "link", name=name, exact=True
        )

    def book_now_link(self, room_name: str) -> Locator:
        """The 'Book now' link inside the card for a room type, e.g. 'Double'."""
        card = self.room_cards.filter(
            has=self.page.get_by_role("heading", name=room_name, exact=True)
        )
        return card.get_by_role("link", name="Book now")

    def fill_contact_form(self, message: ContactMessage) -> None:
        self.name_input.fill(message.name)
        self.email_input.fill(message.email)
        self.phone_input.fill(message.phone)
        self.subject_input.fill(message.subject)
        self.message_input.fill(message.message)

    def submit_contact_form(self) -> None:
        self.submit_button.click()

    def contact_success_message(self, name: str) -> Locator:
        return self.contact_section.get_by_text(f"Thanks for getting in touch {name}!")
