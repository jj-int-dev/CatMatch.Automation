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

    assert landing_page.page.evaluate("localStorage.getItem('i18nextLng') !== null")
    current_language = landing_page.page.evaluate("localStorage.getItem('i18nextLng')")

    if current_language == "en-US":
        # If current is English, toggle to Spanish and confirm localStorage updated
        landing_page.choose_spanish()
        new_language = landing_page.page.evaluate("localStorage.getItem('i18nextLng')")
        assert new_language == "es", (
            f"Expected language to be 'es', but got '{new_language}'"
        )
    elif current_language == "es":
        # If current is Spanish, toggle to English and confirm localStorage updated
        landing_page.choose_english()
        new_language = landing_page.page.evaluate("localStorage.getItem('i18nextLng')")
        assert new_language == "en-US", (
            f"Expected language to be 'en-US', but got '{new_language}'"
        )
    else:
        raise ValueError(f"Unexpected language value: {current_language}")
