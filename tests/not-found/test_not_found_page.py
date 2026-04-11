from playwright.sync_api import Page, expect
from utils.config import settings


def test_not_found_page(page: Page) -> None:
    # Step 1: Go to a non-existent page
    page.goto(f"{settings.base_url}/non-existent-page")

    # Step 2: Verify the 404 message is displayed
    expect(page).to_have_url(f"{settings.base_url}/non-existent-page")
    expect(page.locator("div.badge:has-text('404')")).to_be_visible()
    expect(
        page.locator(
            "h1:has-text('Page Not Found'), h1:has-text('Página No Encontrada')"
        )
    ).to_be_visible()
    expect(
        page.locator("a:has-text('Go Back Home'), a:has-text('Volver a Inicio')")
    ).to_be_visible()
