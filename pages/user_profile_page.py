from playwright.sync_api import Page
from utils.config import settings


class UserProfilePage:
    def __init__(self, page: Page) -> None:
        self.page: Page = page

    def open_profile_picture_modal(self) -> None:
        self.page.get_by_alt_text("Profile").click()

    def upload_profile_picture(self, file_path: str) -> None:
        with self.page.expect_file_chooser() as file_chooser_info:
            self.page.click("button:has-text('Upload'), button:has-text('Subir')")
        file_chooser = file_chooser_info.value
        file_chooser.set_files(file_path)

    def click_sign_out(self) -> None:
        self.page.click("button:has-text('Sign Out'), button:has-text('Cerrar Sesión')")

    def get_current_user_type(self) -> str:
        change_type_button = self.page.locator(
            "button:has-text('Become a rehomer'), button:has-text('Ser Dador en Adopción'), button:has-text('Become an Adopter'), button:has-text('Ser Adoptante')"
        )
        change_type_text = change_type_button.text_content().lower()
        if "rehomer" in change_type_text or "dador" in change_type_text:
            return "adopter"
        elif "adopter" in change_type_text or "adoptante" in change_type_text:
            return "rehomer"
        return ""

    def open_change_user_type_modal(self) -> None:
        self.page.click(
            "button:has-text('Become a rehomer'), button:has-text('Ser Dador en Adopción'), button:has-text('Become an Adopter'), button:has-text('Ser Adoptante')"
        )

    def change_user_type(self) -> None:
        change_user_type_modal = self.page.locator("dialog.modal").nth(1)
        change_user_type_modal.locator("button.btn-warning").click()
        change_user_type_modal.wait_for(state="detached")

    def get_username(self) -> str:
        return self.page.locator("input#displayName").input_value()

    def update_username(self, new_username: str) -> None:
        self.page.fill("input#displayName", new_username)

    def get_date_of_birth(self) -> str:
        return self.page.locator("input#dateOfBirth").input_value()

    def update_date_of_birth(self, date_of_birth: str) -> None:
        self.page.fill("input#dateOfBirth", date_of_birth)

    def get_gender(self) -> str:
        return self.page.locator("select#gender").input_value()

    def update_gender(self, new_gender: str) -> None:
        self.page.select_option("select#gender", new_gender)

    def get_phone_number(self) -> str:
        return self.page.locator("input#phoneNumber").input_value()

    def update_phone_number(self, new_phone_number: str) -> None:
        self.page.fill("input#phoneNumber", new_phone_number)

    def get_bio(self) -> str:
        return self.page.locator("textarea#bio").input_value()

    def update_bio(self, new_bio: str) -> None:
        self.page.fill("textarea#bio", new_bio)

    def save_user_profile(self) -> None:
        self.page.click("button:has-text('Save'), button:has-text('Guardar')")
