from playwright.sync_api import Page, expect
from pages.landing_page import LandingPage


def test_toggle_language(page: Page) -> None:
    landing_page = LandingPage(page)

    # Navigate to the landing page and open the language menu
    landing_page.goto()
    landing_page.open_language_menu()

    # Verify both language option buttons are visible (supports English/Spanish labels)
    expect(landing_page.page.locator("button:has-text('English')")).to_be_visible()
    expect(landing_page.page.locator("button:has-text('Español')")).to_be_visible()

    current_language = landing_page.get_current_language()

    if current_language == "en-US":
        # If current is English, toggle to Spanish and confirm localStorage updated
        landing_page.choose_spanish()
        expect(landing_page.get_current_language()).to_equal("es")
    elif current_language == "es":
        # If current is Spanish, toggle to English and confirm localStorage updated
        landing_page.choose_english()
        expect(landing_page.get_current_language()).to_equal("en-US")
    else:
        raise ValueError(f"Unexpected language value: {current_language}")
