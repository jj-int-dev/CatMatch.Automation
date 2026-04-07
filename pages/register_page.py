from playwright.sync_api import Page
from utils.config import settings


class RegisterPage:
    def __init__(self, page: Page) -> None:
        self.page: Page = page

    def goto(self) -> None:
        self.page.goto(f"{settings.base_url}/register")

    def go_to_login_page(self) -> None:
        self.page.click('a[href="/login"]')
