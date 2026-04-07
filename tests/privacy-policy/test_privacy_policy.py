from playwright.sync_api import Page, expect
from pages.privacy_policy_page import PrivacyPolicyPage


def test_privacy_policy_page(page: Page) -> None:
    privacy_policy_page = PrivacyPolicyPage(page)

    # Step 1: Go to privacy policy page
    privacy_policy_page.goto()

    # Step 2: Verify the page title is correct
    expect(
        privacy_policy_page.page.locator(
            "h1:has-text('Privacy Policy'), h1:has-text('Política de Privacidad')"
        )
    ).to_be_visible()
