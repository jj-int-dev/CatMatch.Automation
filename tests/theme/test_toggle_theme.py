from playwright.sync_api import Page, expect
from pages.landing_page import LandingPage


def test_toggle_theme(page: Page) -> None:
    landing_page = LandingPage(page)

    # Navigate to the landing page and open the theme/settings menu
    # - `goto()` loads the app landing page in the browser
    # - `open_theme_menu()` opens the UI control where theme choices are shown
    landing_page.goto()
    landing_page.open_theme_menu()

    # Verify both theme option buttons are visible (supports English/Spanish labels)
    expect(
        landing_page.page.locator("button:has-text('Light'), button:has-text('Claro')")
    ).to_be_visible()
    expect(
        landing_page.page.locator("button:has-text('Dark'), button:has-text('Oscuro')")
    ).to_be_visible()

    # Ensure a theme value is stored in localStorage and read the current value
    assert landing_page.page.evaluate("localStorage.getItem('catmatch-theme') !== null")
    current_theme = landing_page.page.evaluate("localStorage.getItem('catmatch-theme')")

    if current_theme == "light":
        # If current is light, toggle to dark and confirm localStorage updated
        landing_page.choose_dark_theme()
        new_theme = landing_page.page.evaluate("localStorage.getItem('catmatch-theme')")
        assert new_theme == "dark", (
            f"Expected theme to be 'dark', but got '{new_theme}'"
        )
    elif current_theme == "dark":
        # If current is dark, toggle to light and confirm localStorage updated
        landing_page.choose_light_theme()
        new_theme = landing_page.page.evaluate("localStorage.getItem('catmatch-theme')")
        assert new_theme == "light", (
            f"Expected theme to be 'light', but got '{new_theme}'"
        )
    else:
        raise ValueError(f"Unexpected theme value: {current_theme}")
