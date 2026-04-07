from playwright.sync_api import Page

from pages.login_page import LoginPage
from pages.register_page import RegisterPage
from utils.config import settings


def test_toggle_between_login_and_register(page: Page) -> None:
    login_page = LoginPage(page)
    register_page = RegisterPage(page)

    # Step 1: Go to login page and verify it's the login page
    login_page.goto()
    assert page.url == f"{settings.base_url}/login"

    # Step 2: Click "Don't have an account? Register" and verify it goes to register page
    login_page.go_to_register_page()
    assert page.url == f"{settings.base_url}/register"

    # Step 3: Click "Already have an account? Login" and verify it goes back to login page
    register_page.go_to_login_page()
    assert page.url == f"{settings.base_url}/login"
