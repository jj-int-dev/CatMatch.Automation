from playwright.sync_api import Page
from utils.config import settings
from pages.authenticated_page import AuthenticatedPage


class RehomerDashboardPage(AuthenticatedPage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)

    def goto(self) -> None:
        self.page.goto(f"{settings.base_url}/rehomer/dashboard")

    def click_create_listing(self) -> None:
        self.page.click("button:has-text('Add'), button:has-text('Crear')")

    def upload_listing_photos(self, file_paths: list[str]) -> None:
        with self.page.expect_file_chooser() as file_chooser_info:
            self.page.click("label[for='photo-upload']")
        file_chooser = file_chooser_info.value
        file_chooser.set_files(file_paths)

    def set_name(self, name: str) -> None:
        self.page.fill("input#name", name)

    def set_age(self, age: str) -> None:
        self.page.fill("input#age", age)

    def set_gender(self, gender: str) -> None:
        self.page.select_option("select#gender", gender)

    def set_neutered(self, neutered: bool) -> None:
        if neutered:
            self.page.check("input[value='yes']")
        else:
            self.page.check("input[value='no']")

    def set_description(self, description: str) -> None:
        self.page.fill("textarea#description", description)

    def set_address(self, address: str) -> None:
        self.page.locator("input#address").press_sequentially(address, delay=100)
        self.page.locator("div.z-20").locator("button").first.click()

    def save_listing(self) -> None:
        self.page.click(
            "button:has-text('Create Listing'), button:has-text('Publicar')"
        )
        self.page.wait_for_url(
            f"{settings.base_url}/rehomer/animal/edit/*", timeout=60_000
        )

    def open_delete_listing_modal(self, cat_name: str) -> None:
        self.page.click(
            f"tr:has-text('{cat_name}') button[aria-label='Delete'], tr:has-text('{cat_name}') button[aria-label='Eliminar']"
        )

    def confirm_delete_listing(self) -> None:
        delete_listing_modal = self.page.locator("dialog.modal")
        delete_listing_modal.locator(
            "button:has-text('Yes, Delete Listing'), button:has-text('Sí, eliminar gato')"
        ).click()
        delete_listing_modal.wait_for(state="detached")
