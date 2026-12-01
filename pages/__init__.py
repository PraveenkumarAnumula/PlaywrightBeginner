"""Page Objects: one class per page of the application.

A page object hides *how* to find things on a page (locators) behind
readable methods, so tests describe *what* the user does.
"""

from pages.admin_login_page import AdminLoginPage
from pages.admin_rooms_page import AdminRoomsPage
from pages.home_page import HomePage
from pages.reservation_page import ReservationPage

__all__ = ["AdminLoginPage", "AdminRoomsPage", "HomePage", "ReservationPage"]
