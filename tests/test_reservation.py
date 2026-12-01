"""The room reservation page.

We only test validation here: the demo site is shared by many people, so
real bookings can clash on dates and make tests flaky.
"""

from datetime import date, timedelta

import pytest
from playwright.sync_api import expect

from pages import ReservationPage

pytestmark = [pytest.mark.ui]


def future_dates(days_ahead: int = 60, nights: int = 2) -> tuple[str, str]:
    checkin = date.today() + timedelta(days=days_ahead)
    return checkin.isoformat(), (checkin + timedelta(days=nights)).isoformat()


@pytest.fixture
def opened_room(reservation_page: ReservationPage) -> ReservationPage:
    checkin, checkout = future_dates()
    return reservation_page.open_room(room_id=1, checkin=checkin, checkout=checkout)


@pytest.mark.smoke
def test_reservation_page_shows_booking_panel(opened_room: ReservationPage) -> None:
    expect(opened_room.book_heading).to_be_visible()
    expect(opened_room.price_summary).to_be_visible()
    expect(opened_room.reserve_button).to_be_visible()


def test_reserve_now_reveals_guest_form(opened_room: ReservationPage) -> None:
    opened_room.start_reservation()

    for field in [
        opened_room.firstname_input,
        opened_room.lastname_input,
        opened_room.email_input,
        opened_room.phone_input,
    ]:
        expect(field).to_be_visible()
    expect(opened_room.cancel_button).to_be_visible()


def test_empty_guest_form_shows_errors(opened_room: ReservationPage) -> None:
    opened_room.start_reservation()
    opened_room.submit()

    expect(opened_room.errors).to_contain_text("Firstname should not be blank")
    expect(opened_room.errors).to_contain_text("Lastname should not be blank")


def test_cancel_hides_guest_form(opened_room: ReservationPage) -> None:
    opened_room.start_reservation()
    opened_room.cancel_button.click()

    expect(opened_room.firstname_input).to_be_hidden()
