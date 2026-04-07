from playwright.sync_api import Page, expect
from pages.safety_tips_page import SafetyTipsPage


def test_safety_tips_page(page: Page) -> None:
    safety_tips_page = SafetyTipsPage(page)

    # Step 1: Go to safety tips page
    safety_tips_page.goto()

    # Step 2: Verify the page title is correct
    expect(
        safety_tips_page.page.locator(
            "h1:has-text('Safe & Responsible Cat Adoption'), h1:has-text('Adopción Segura y Responsable de Gatos')"
        )
    ).to_be_visible()
