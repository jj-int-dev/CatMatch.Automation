from playwright.sync_api import Page, expect
from pages.login_page import LoginPage
from pages.user_profile_page import UserProfilePage
from utils.config import settings
from pathlib import Path


def test_user_profile(page: Page) -> None:
    login_page = LoginPage(page)

    # Log in with valid credentials
    login_page.goto()
    login_page.login(
        settings.test_users["adopter"].email, settings.test_users["adopter"].password
    )

    user_profile_page = UserProfilePage(login_page.page)

    # Verify that we are redirected to the user profile page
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

    # Get value of gender select element and toggle it to another option
    current_gender = user_profile_page.page.locator("select#gender").evaluate(
        "node => node.value"
    )

    if not current_gender or current_gender == "Man":
        user_profile_page.set_gender("Woman")
    else:
        user_profile_page.set_gender("Man")

    new_gender = user_profile_page.page.locator("select#gender").evaluate(
        "node => node.value"
    )

    assert new_gender != current_gender, (
        f"Expected gender to be different from '{current_gender}', but got '{new_gender}'"
    )

    # TODO: set username to "Test Adopter {random number between 18 and 90}"
    # update date of birth in calendar to a random date beween 01/01/1920 and yesterday's date
    # get phone number. if it's +1234567890, change it to +0987654321, and vice versa
    # Update Bio to "This is a test bio. Random number: {random number between 1 and 200}"
    # press save button and verify that the changes are saved by checking the values of the respective fields
    # click sign out button and verify that we are redirected to the login page
