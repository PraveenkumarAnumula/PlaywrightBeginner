"""The admin rooms page: /admin/rooms (requires login)."""

from playwright.sync_api import Locator, Page

from pages.base_page import BasePage
from utils.test_data import Room


class AdminRoomsPage(BasePage):
    PATH = "/admin/rooms"

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.logout_button = page.get_by_role("button", name="Logout")
        self.create_button = page.get_by_role("button", name="Create")
        self.room_rows = page.get_by_test_id("roomlisting")

        # "Create room" form
        self.room_name_input = page.get_by_test_id("roomName")
        self.type_select = page.locator("#type")
        self.accessible_select = page.locator("#accessible")
        self.price_input = page.locator("#roomPrice")

    def nav_link(self, name: str) -> Locator:
        return self.page.get_by_role("link", name=name)

    def create_room(self, room: Room) -> None:
        self.room_name_input.fill(room.name)
        self.type_select.select_option(room.type)
        self.accessible_select.select_option(str(room.accessible).lower())
        self.price_input.fill(str(room.price))
        for feature in room.features:
            # Checkboxes have ids like wifiCheckbox, tvCheckbox, safeCheckbox
            self.page.locator(f"#{feature.lower()}Checkbox").check()
        self.create_button.click()

    def row_for(self, room_name: str) -> Locator:
        return self.room_rows.filter(has_text=room_name)
