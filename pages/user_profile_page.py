from playwright.sync_api import Page
from utils.config import settings


class UserProfilePage:
    def __init__(self, page: Page) -> None:
        self.page: Page = page

    def wait_for_profile_page(self) -> None:
        self.page.wait_for_url(f"{settings.base_url}/user-profile")

    def click_sign_out(self) -> None:
        self.page.click("button:has-text('Sign Out'), button:has-text('Cerrar Sesión')")

    def wait_for_login_page(self) -> None:
        self.page.wait_for_url(f"{settings.base_url}/login")
