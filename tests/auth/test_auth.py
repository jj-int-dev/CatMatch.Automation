from playwright.sync_api import Page, expect
from pages.login_page import LoginPage
from pages.register_page import RegisterPage
from pages.user_profile_page import UserProfilePage
from utils.config import settings


def test_adopter_can_login_and_logout(page: Page) -> None:
    login_page = LoginPage(page)

    # Step 1: Go to login page
    login_page.goto()

    # Step 2: Log in
    login_page.login(
        settings.test_users["adopter"].email,
        settings.test_users["adopter"].password,
    )

    # Step 3: Verify redirect to profile
    profile_page = UserProfilePage(login_page.page)
    expect(profile_page.page).to_have_url(f"{settings.base_url}/user-profile")

    # Step 4: Sign out
    profile_page.click_sign_out()

    # Step 5: Verify redirect back to login
    expect(profile_page.page).to_have_url(f"{settings.base_url}/login")


def test_rehomer_can_login_and_logout(page: Page) -> None:
    login_page = LoginPage(page)

    # Step 1: Go to login page
    login_page.goto()

    # Step 2: Log in
    login_page.login(
        settings.test_users["rehomer"].email,
        settings.test_users["rehomer"].password,
    )

    # Step 3: Verify redirect to profile
    profile_page = UserProfilePage(login_page.page)
    expect(profile_page.page).to_have_url(f"{settings.base_url}/user-profile")

    # Step 4: Sign out
    profile_page.click_sign_out()

    # Step 5: Verify redirect back to login
    expect(profile_page.page).to_have_url(f"{settings.base_url}/login")


def test_toggle_between_login_and_register(page: Page) -> None:
    login_page = LoginPage(page)

    # Step 1: Go to login page and verify it's the login page
    login_page.goto()
    expect(login_page.page).to_have_url(f"{settings.base_url}/login")

    # Step 2: Click "Don't have an account? Register" and verify it goes to register page
    login_page.go_to_register_page()
    register_page = RegisterPage(login_page.page)
    expect(register_page.page).to_have_url(f"{settings.base_url}/register")

    # Step 3: Click "Already have an account? Login" and verify it goes back to login page
    register_page.go_to_login_page()
    expect(login_page.page).to_have_url(f"{settings.base_url}/login")
