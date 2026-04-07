from playwright.sync_api import Page
from utils.config import settings


class LoginPage:
    def __init__(self, page: Page) -> None:
        self.page: Page = page

    def goto(self) -> None:
        self.page.goto(f"{settings.base_url}/login")

    def login(self, email: str, password: str) -> None:
        self.page.fill('input[type="email"]', email)
        self.page.fill('input[name="password"]', password)
        self.page.click('button[type="submit"]')

    def go_to_register_page(self) -> None:
        self.page.click('a[href="/register"]')
