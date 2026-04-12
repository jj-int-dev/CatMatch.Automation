from playwright.sync_api import Page, expect
from pages.login_page import LoginPage
from pages.rehomer_dashboard_page import RehomerDashboardPage
from utils.config import settings
from pathlib import Path


def test_create_and_delete_listing(page: Page) -> None:
    login_page = LoginPage(page)

    # Log in with valid credentials
    login_page.goto()
    login_page.login(
        settings.test_users["rehomer"].email, settings.test_users["rehomer"].password
    )

    # Verify that we can navigate to the rehomer dashboard page
    rehomer_dashboard_page = RehomerDashboardPage(login_page.page)
    rehomer_dashboard_page.goto()
    expect(rehomer_dashboard_page.page).to_have_url(
        f"{settings.base_url}/rehomer/dashboard"
    )

    # Click the create listing button
    rehomer_dashboard_page.click_create_listing()

    # Verify that we are on the create listing page
    expect(rehomer_dashboard_page.page).to_have_url(
        f"{settings.base_url}/rehomer/animal/add"
    )

    # Upload listing photos
    test_images_paths = [
        str(Path(__file__).parent.parent / "static" / "assets" / "test_cat_img_1.webp"),
        str(Path(__file__).parent.parent / "static" / "assets" / "test_cat_img_2.webp"),
        str(Path(__file__).parent.parent / "static" / "assets" / "test_cat_img_3.webp"),
        str(Path(__file__).parent.parent / "static" / "assets" / "test_cat_img_4.webp"),
        str(Path(__file__).parent.parent / "static" / "assets" / "test_cat_img_5.webp"),
    ]
    rehomer_dashboard_page.upload_listing_photos(test_images_paths)

    # Fill out the listing form
    test_cat_name = "Test Cat"
    rehomer_dashboard_page.set_name(test_cat_name)
    rehomer_dashboard_page.set_age("2")
    rehomer_dashboard_page.set_gender("Male")
    rehomer_dashboard_page.set_neutered(True)
    rehomer_dashboard_page.set_description("This is a test cat listing.")
    rehomer_dashboard_page.set_address("New York")

    # Save the listing
    rehomer_dashboard_page.save_listing()

    # Go back to the dashboard page
    rehomer_dashboard_page.goto()

    # Open the delete listing modal for the created listing
    rehomer_dashboard_page.open_delete_listing_modal(test_cat_name)

    # Confirm the deletion of the listing
    rehomer_dashboard_page.confirm_delete_listing()

    # Verify that the listing is no longer visible on the dashboard page
    expect(
        rehomer_dashboard_page.page.locator(f"tr:has-text('{test_cat_name}')")
    ).to_be_hidden()

    # Click sign out button
    rehomer_dashboard_page.click_sign_out()

    # Verify that we are redirected to the login page
    expect(rehomer_dashboard_page.page).to_have_url(f"{settings.base_url}/login")
