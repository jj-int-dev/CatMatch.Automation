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
    current_theme = landing_page.get_current_theme()

    if current_theme == "light":
        # If current is light, toggle to dark and confirm localStorage updated
        landing_page.choose_dark_theme()
        expect(landing_page.get_current_theme()).to_equal("dark")
    elif current_theme == "dark":
        # If current is dark, toggle to light and confirm localStorage updated
        landing_page.choose_light_theme()
        expect(landing_page.get_current_theme()).to_equal("light")
    else:
        raise ValueError(f"Unexpected theme value: {current_theme}")
