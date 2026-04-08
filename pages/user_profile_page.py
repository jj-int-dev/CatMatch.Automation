from playwright.sync_api import Page
from utils.config import settings


class UserProfilePage:
    def __init__(self, page: Page) -> None:
        self.page: Page = page

    def wait_for_profile_page(self) -> None:
        self.page.wait_for_url(f"{settings.base_url}/user-profile")

    def open_profile_picture_modal(self) -> None:
        self.page.get_by_alt_text("Profile").click()

    def upload_profile_picture(self, file_path: str) -> None:
        with self.page.expect_file_chooser() as file_chooser_info:
            self.page.click("button:has-text('Upload'), button:has-text('Subir')")
        file_chooser = file_chooser_info.value
        file_chooser.set_files(file_path)

    def set_gender(self, gender: str) -> None:
        self.page.select_option("select#gender", gender)

    def click_sign_out(self) -> None:
        self.page.click("button:has-text('Sign Out'), button:has-text('Cerrar Sesión')")

    def wait_for_login_page(self) -> None:
        self.page.wait_for_url(f"{settings.base_url}/login")
