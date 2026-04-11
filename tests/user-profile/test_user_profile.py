from playwright.sync_api import Page, expect
from pages.login_page import LoginPage
from pages.user_profile_page import UserProfilePage
from utils.config import settings
from pathlib import Path
from datetime import date, timedelta
import random


def test_user_profile(page: Page) -> None:
    login_page = LoginPage(page)

    # Log in with valid credentials
    login_page.goto()
    login_page.login(
        settings.test_users["adopter"].email, settings.test_users["adopter"].password
    )

    # Verify that we are redirected to the user profile page
    user_profile_page = UserProfilePage(login_page.page)
    expect(user_profile_page.page).to_have_url(f"{settings.base_url}/user-profile")

    # Open the profile picture modal
    user_profile_page.open_profile_picture_modal()

    # Verify that the profile picture modal is visible
    expect(
        user_profile_page.page.locator(
            "button:has-text('Upload'), button:has-text('Subir')"
        )
    ).to_be_visible()

    # Upload the profile picture
    test_image_path = str(
        Path(__file__).parent.parent / "static" / "assets" / "test_adopter.webp"
    )
    user_profile_page.upload_profile_picture(test_image_path)

    # Verify that the profile picture is updated by checking the screenshot of the profile picture element
    expect(user_profile_page.page.get_by_alt_text("Profile")).to_have_screenshot(
        test_image_path
    )

    # Get current usernamae
    current_username = user_profile_page.get_username()

    # Get current date of birth
    current_date_of_birth = user_profile_page.get_date_of_birth()

    # Get current gender
    current_gender = user_profile_page.get_gender()

    # Get current phone number
    current_phone_number = user_profile_page.get_phone_number()

    # Get current bio
    current_bio = user_profile_page.get_bio()

    # Verify existing user profile data
    expect(current_username).to_not_be_empty()
    expect(current_date_of_birth).to_not_be_empty()
    expect(current_gender).to_equal("Man") or expect(current_gender).to_equal("Woman")
    expect(current_phone_number).to_not_be_empty()
    expect(current_bio).to_not_be_empty()

    # Update username to "Test Adopter {random number between 18 and 90}"
    new_username = f"Test Adopter {settings.random.randint(18, 90)}"
    user_profile_page.update_username(new_username)

    # Update date of birth in calendar to a random date between 01/01/1920 and yesterday's date
    min_date = date(1920, 1, 1)
    max_date = date.today() - timedelta(days=1)
    random_date_of_birth = random.randrange((max_date - min_date).days) + min_date
    user_profile_page.update_date_of_birth(random_date_of_birth.strftime("%Y-%m-%d"))

    # Toggle gender
    new_gender = "Woman" if not current_gender or current_gender == "Man" else "Man"
    user_profile_page.update_gender(new_gender)

    # Update phone number to +1234567890 if it's not already, otherwise change it to +0987654321
    new_phone_number = (
        "+1234567890" if current_phone_number != "+1234567890" else "+0987654321"
    )
    user_profile_page.update_phone_number(new_phone_number)

    # Update Bio to "This is a test bio. Random number: {random number between 1 and 200}"
    new_bio = f"This is a test bio. Random number: {random.randint(1, 200)}"
    user_profile_page.update_bio(new_bio)

    # Save user profile updates
    user_profile_page.save_user_profile()

    # Verify that the user profile has been updated
    expect(user_profile_page.get_username()).to_equal(new_username)
    expect(user_profile_page.get_date_of_birth()).to_equal(
        random_date_of_birth.strftime("%Y-%m-%d")
    )
    expect(user_profile_page.get_gender()).to_equal(new_gender)
    expect(user_profile_page.get_phone_number()).to_equal(new_phone_number)
    expect(user_profile_page.get_bio()).to_equal(new_bio)

    # Click sign out button
    user_profile_page.click_sign_out()

    # Verify that we are redirected to the login page
    expect(user_profile_page.page).to_have_url(f"{settings.base_url}/login")


def test_change_user_type(page: Page) -> None:
    login_page = LoginPage(page)

    # Log in with valid credentials
    login_page.goto()
    login_page.login(
        settings.test_users["type-switch"].email,
        settings.test_users["type-switch"].password,
    )

    # Verify that we are redirected to the user profile page
    user_profile_page = UserProfilePage(login_page.page)
    expect(user_profile_page.page).to_have_url(f"{settings.base_url}/user-profile")

    # Get current user type
    current_user_type = user_profile_page.get_current_user_type()
    expect(current_user_type).to_be_one_of(["adopter", "rehomer"])

    # Open the change user type modal
    user_profile_page.open_change_user_type_modal()

    # Change the user type
    user_profile_page.change_user_type()

    # Verify that the user type has been changed
    new_user_type = user_profile_page.get_current_user_type()
    expect(new_user_type).to_be_one_of(["adopter", "rehomer"])
    expect(new_user_type).to_not_equal(current_user_type)

    # Click sign out button
    user_profile_page.click_sign_out()

    # Verify that we are redirected to the login page
    expect(user_profile_page.page).to_have_url(f"{settings.base_url}/login")
