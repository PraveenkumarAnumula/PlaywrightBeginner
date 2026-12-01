"""Shared behaviour for every page object."""

from playwright.sync_api import Page


class BasePage:
    # Each page sets its own path, e.g. "/admin". Relative to base_url.
    PATH = "/"

    def __init__(self, page: Page) -> None:
        self.page = page

    def open(self) -> "BasePage":
        """Navigate to this page. base_url comes from pyproject.toml."""
        self.page.goto(self.PATH)
        return self
