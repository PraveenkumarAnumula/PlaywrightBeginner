"""Test data builders.

Keeping data in small dataclasses makes tests short and lets you create
variations easily, e.g. `valid_contact_message(subject="Hi")`.
"""

import random
from dataclasses import dataclass, field, replace


@dataclass(frozen=True)
class ContactMessage:
    name: str
    email: str
    phone: str
    subject: str
    message: str


@dataclass(frozen=True)
class Guest:
    firstname: str
    lastname: str
    email: str
    phone: str


@dataclass(frozen=True)
class Room:
    name: str
    type: str = "Single"  # Single | Twin | Double | Family | Suite
    accessible: bool = True
    price: int = 120
    features: list[str] = field(default_factory=lambda: ["WiFi", "TV"])


def valid_contact_message(**overrides: str) -> ContactMessage:
    """A message that passes all form validation. Override any field."""
    base = ContactMessage(
        name="Playwright Learner",
        email="learner@example.com",
        phone="01234567890",
        subject="Booking enquiry",
        message="Hello! This is an automated test message from a Playwright POC.",
    )
    return replace(base, **overrides)


def valid_guest(**overrides: str) -> Guest:
    base = Guest(
        firstname="Playwright",
        lastname="Learner",
        email="learner@example.com",
        phone="01234567890",
    )
    return replace(base, **overrides)


def unique_room() -> Room:
    """A room with a random name so parallel/repeated runs don't clash."""
    return Room(name=f"PW{random.randint(1000, 9999)}")
