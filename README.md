# CatMatch Automation

Playwright + pytest automation suite for the CatMatch web app.

**Requirements:**

- Python 3.14+ (project requires >=3.14)
- A virtual environment (recommended)
- Playwright browsers installed (`playwright install`)

**Setup (local) using `uv`:**

`uv` manages virtual environments and project dependencies for you. If you don't have `uv` installed, install it once globally (see https://docs.astral.sh/uv/):

```bash
pip install uv
```

Then install project dependencies and Playwright browsers:

```bash
uv sync         # installs dependencies from pyproject.toml into an isolated venv
uv run playwright install
```

`uv` automatically handles activating the virtual environment when running commands with `uv run`.

**Environment variables:**
The tests read required values from environment variables (see `utils/config.py`). Provide these in a `.env` file at the repo root or export them in your shell:

- `BASE_URL` - base URL of the running CatMatch app (e.g. https://localhost:3000)
- `TEST_ADOPTER_EMAIL`
- `TEST_ADOPTER_PASSWORD`
- `TEST_REHOMER_EMAIL`
- `TEST_REHOMER_PASSWORD`

Example `.env`:

```text
BASE_URL=https://staging.example.com
TEST_ADOPTER_EMAIL=adopter@example.com
TEST_ADOPTER_PASSWORD=secret
TEST_REHOMER_EMAIL=rehomer@example.com
TEST_REHOMER_PASSWORD=secret
```

**Run tests:**

Run the full suite:

```bash
uv run pytest -v
```

Run a single test:

```bash
uv run pytest tests/auth/test_login_logout.py::test_adopter_can_login_and_logout -q
```

**Playwright configuration:**

- Centralized in the pytest fixture `playwright_config()` in [tests/conftest.py](tests/conftest.py).
- The fixture controls `headless`, `timeout`, `viewport`, and `ignore_https_errors`.
- `browser_type_launch_args` and `browser_context_args` are provided so pytest-playwright can launch the browser and create contexts with the configured values.
- Timeouts and viewport are applied to the runtime `page` in the autouse fixture `configure_page` to ensure consistent behavior across tests.

**CI notes:**

- Set `headless: True` in the `playwright_config()` fixture (or override via environment/CI config).

**Files of interest:**

- `tests/conftest.py` — pytest fixtures and central Playwright config
- `pages/` — page objects used by tests
  - `pages/landing_page.py` — page object for the landing page with theme and language controls
  - `pages/login_page.py` — page object for login functionality
  - `pages/register_page.py` — page object for registration
  - `pages/user_profile_page.py` — page object for user profile
  - `pages/privacy_policy_page.py` — page object for privacy policy page
  - `pages/safety_tips_page.py` — page object for safety tips page
- `tests/auth/test_login_logout.py` — end-to-end tests for login and logout functionality
- `tests/auth/test_toggle_registration_login.py` — tests toggling between login and registration pages
- `tests/language/test_toggle_language.py` — tests language switching between English and Spanish
- `tests/not-found/test_not_found_page.py` — tests 404 not found page
- `tests/privacy-policy/test_privacy_policy.py` — tests privacy policy page content
- `tests/safety-tips/test_safety_tips.py` — tests safety tips page content
- `tests/theme/test_toggle_theme.py` — tests theme switching between light and dark modes
