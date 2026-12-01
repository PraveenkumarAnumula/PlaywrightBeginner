# 🎭 Playwright Beginner POC (Python + pytest)

UI and API test automation for the practice app
**<https://automationintesting.online>** (Shady Meadows B&B, a demo
"restful-booker-platform" site built for testers).

## What's covered

| Area | File | Tests |
|---|---|---|
| Home page smoke | `tests/test_home.py` | title, rooms list, navigation links, Admin link, Book now |
| Contact form | `tests/test_contact_form.py` | valid submit, required fields, field validation (parametrized) |
| Reservation | `tests/test_reservation.py` | booking panel, guest form, validation, cancel |
| Admin | `tests/test_admin.py` | login, wrong password, menu, logout, create room (+ cleanup) |
| REST API | `tests/test_api.py` | rooms, branding, messages, auth (no browser) |

## Project structure

```
pages/              Page Object Model: one class per page
  base_page.py        shared open() logic
  home_page.py        home page + contact form
  reservation_page.py
  admin_login_page.py
  admin_rooms_page.py
tests/              test files (pytest finds test_*.py automatically)
  conftest.py         shared fixtures (page objects, logged-in admin, API client)
utils/test_data.py  test data builders (dataclasses)
config.py           settings (admin credentials from env vars)
pyproject.toml      packages + pytest settings (base_url, browser, reports)
.github/workflows/  runs the tests on GitHub on every push
```

## Setup (one time, Windows)

Requires Python 3.12+, [uv](https://docs.astral.sh/uv/), and Git.

```powershell
uv sync                                        # create .venv + install packages
uv run python -m playwright install chromium   # download the test browser
```

## Running tests

```powershell
uv run pytest                          # everything (headless, ~2-3 min)
uv run pytest -m smoke                 # only quick smoke tests
uv run pytest -m api                   # only API tests (fast, no browser)
uv run pytest tests/test_admin.py      # one file
uv run pytest -k "contact"             # tests whose name contains "contact"
uv run pytest --headed --slowmo 500    # watch the browser, slowed down
uv run pytest --browser firefox        # another browser (install it first)
uv run pytest -n auto                  # parallel: needs `uv add --dev pytest-xdist`
```

> If Windows blocks `pytest.exe` ("Access is denied" / Smart App Control),
> use `uv run python -m pytest ...` instead. It works the same way.

**Results:**
- **HTML report:** `reports/report.html`. Open it in a browser.
- **Failure evidence:** `test-results/` gets a screenshot, video and trace for each failed test.
  To replay a trace step by step:
  `uv run python -m playwright show-trace test-results/<test-folder>/trace.zip`

## Handy Playwright tools

```powershell
# Record clicks in a real browser and get Python code + locators for free
uv run python -m playwright codegen https://automationintesting.online

# Step through a test with the Playwright Inspector
$env:PWDEBUG=1; uv run pytest tests/test_home.py -k welcome; Remove-Item Env:PWDEBUG
```

In VS Code: open a test file and press **F5** (runs it headed and slowed
down), or use the **Testing** panel (flask icon) to run single tests.

## Concepts to learn from this repo

| Concept | Where to look |
|---|---|
| Locators (`get_by_role`, `get_by_label`, `get_by_test_id`, `exact=True`) | `pages/*.py` |
| Auto-waiting assertions (`expect(...).to_be_visible()`) | any test |
| Page Object Model | `pages/` |
| Fixtures and setup/teardown (`yield`) | `tests/conftest.py`, `new_room` in `test_admin.py` |
| Parametrization (one test, many inputs) | `test_invalid_field_shows_error` |
| Markers (`smoke`, `ui`, `api`) | top of each test file, `pyproject.toml` |
| API testing with Playwright | `tests/test_api.py` |
| Reusing the browser's login for API calls | cleanup in `new_room` fixture |
| CI pipeline | `.github/workflows/tests.yml` |

## Practice exercises

1. Add a test that the footer shows the phone number `012345678901`.
2. Use `codegen` to record logging in and opening **Messages**, then turn it into a page object.
3. Write an API test: log in, create a room via `POST /api/room`, check it appears on the home page (UI), and delete it.
4. Make a full booking with random future dates, and assert the confirmation message.
5. Run the suite in Firefox and WebKit (`uv run python -m playwright install firefox webkit`).

## Daily Git routine

```powershell
git pull                       # start of the day
# ...work...
git add -A
git commit -m "Describe what you changed"
git push                       # before you leave
```
(In VS Code, Ctrl+Shift+G → message → Ctrl+Enter commits **and** pushes.)

## Notes

- The demo site is shared and resets its data periodically, so tests avoid
  relying on data created by other people, and clean up after themselves.
- Admin credentials `admin` / `password` are the public demo ones; override
  with the `ADMIN_USERNAME` / `ADMIN_PASSWORD` environment variables.
