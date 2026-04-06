import pytest
from playwright.sync_api import Page


from utils.config import settings


@pytest.fixture(scope="session")
def playwright_config() -> dict:
    """Central pytest fixture providing Playwright configuration.

    Other pytest-playwright fixtures should depend on this so there's a
    single source of truth for Playwright settings in tests.
    """
    # Centralized Playwright configuration used by pytest fixtures.
    # Adjust values here or read environment variables if needed for CI.
    return {
        "headless": False,  # True in CI
        "timeout": 30_000,
        "viewport": {"width": 1280, "height": 720},
        "ignore_https_errors": True,
    }


@pytest.fixture(autouse=True)
def configure_page(page: Page, playwright_config: dict) -> None:
    """Autouse fixture that adjusts the plugin-provided `page`/context
    to match project configuration (timeouts, viewport). Uses the sync
    Playwright API so pytest-playwright can operate without asyncio.
    """

    # Ensure context and page have sane defaults so actions/waits don't hang
    page.context.set_default_timeout(playwright_config["timeout"])  # type: ignore
    page.context.set_default_navigation_timeout(playwright_config["timeout"])  # type: ignore

    # Ensure viewport matches config (page may already have a viewport).
    viewport = playwright_config.get("viewport")
    if viewport:
        page.set_viewport_size(viewport)  # type: ignore


@pytest.fixture(scope="session")
def browser_type_launch_args(playwright_config: dict) -> dict:
    """Provide launch args for the browser (used by pytest-playwright)."""
    return {"headless": playwright_config.get("headless", True)}


@pytest.fixture(scope="session")
def browser_context_args(playwright_config: dict) -> dict:
    """Provide context args for the browser context (used by pytest-playwright)."""
    # Only provide context args that pytest-playwright will consume directly.
    # `viewport` and timeouts are applied in `configure_page` to keep a
    # single source of truth for those settings.
    return {
        "base_url": settings.base_url,
        "ignore_https_errors": playwright_config.get("ignore_https_errors", False),
    }
