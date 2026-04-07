from playwright.sync_api import Page

from pages.login_page import LoginPage
from pages.user_profile_page import UserProfilePage
from utils.config import settings


def test_adopter_can_login_and_logout(page: Page) -> None:
    login_page = LoginPage(page)
    profile_page = UserProfilePage(page)

    # Step 1: Go to login page
    login_page.goto()

    # Step 2: Log in
    login_page.login(
        settings.test_users["adopter"].email,
        settings.test_users["adopter"].password,
    )

    # Step 3: Verify redirect to profile
    profile_page.wait_for_profile_page()
    assert page.url == f"{settings.base_url}/user-profile"

    # Step 4: Sign out
    profile_page.click_sign_out()

    # Step 5: Verify redirect back to login
    profile_page.wait_for_login_page()
    assert page.url == f"{settings.base_url}/login"


def test_rehomer_can_login_and_logout(page: Page) -> None:
    login_page = LoginPage(page)
    profile_page = UserProfilePage(page)

    # Step 1: Go to login page
    login_page.goto()

    # Step 2: Log in
    login_page.login(
        settings.test_users["rehomer"].email,
        settings.test_users["rehomer"].password,
    )

    # Step 3: Verify redirect to profile
    profile_page.wait_for_profile_page()
    assert page.url == f"{settings.base_url}/user-profile"

    # Step 4: Sign out
    profile_page.click_sign_out()

    # Step 5: Verify redirect back to login
    profile_page.wait_for_login_page()
    assert page.url == f"{settings.base_url}/login"
