"""The 'Send Us a Message' contact form on the home page."""

import pytest
from playwright.sync_api import expect

from pages import HomePage
from utils.test_data import valid_contact_message

pytestmark = [pytest.mark.ui]


@pytest.mark.smoke
def test_valid_message_shows_thank_you(home_page: HomePage) -> None:
    message = valid_contact_message()

    home_page.fill_contact_form(message)
    home_page.submit_contact_form()

    expect(home_page.contact_success_message(message.name)).to_be_visible()


def test_empty_form_shows_all_required_errors(home_page: HomePage) -> None:
    home_page.submit_contact_form()

    errors = home_page.contact_errors
    expect(errors).to_be_visible()
    for field in ["Name", "Email", "Phone", "Subject", "Message"]:
        expect(errors).to_contain_text(f"{field} may not be blank")


# One test function, run once per row: this is "parametrization".
@pytest.mark.parametrize(
    ("field", "bad_value", "expected_error"),
    [
        ("phone", "123", "Phone must be between 11 and 21 characters."),
        ("subject", "Hi", "Subject must be between 5 and 100 characters."),
        ("message", "Too short", "Message must be between 20 and 2000 characters."),
        ("email", "not-an-email", "must be a well-formed email address"),
    ],
    ids=["short-phone", "short-subject", "short-message", "invalid-email"],
)
def test_invalid_field_shows_error(
    home_page: HomePage, field: str, bad_value: str, expected_error: str
) -> None:
    message = valid_contact_message(**{field: bad_value})

    home_page.fill_contact_form(message)
    home_page.submit_contact_form()

    expect(home_page.contact_errors).to_contain_text(expected_error)
    expect(home_page.contact_success_message(message.name)).to_be_hidden()
