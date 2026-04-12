from playwright.sync_api import Page, expect
from pages.faq_page import FAQPage


def test_faq_page(page: Page) -> None:
    faq_page = FAQPage(page)

    # Step 1: Go to FAQ page
    faq_page.goto()

    # Step 2: Verify the page title is correct
    expect(
        faq_page.page.locator(
            "h1:has-text('Frequently Asked Questions'), h1:has-text('Preguntas Frecuentes')"
        )
    ).to_be_visible()
