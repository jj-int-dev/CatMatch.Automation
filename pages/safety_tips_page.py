from playwright.sync_api import Page
from utils.config import settings


class SafetyTipsPage:
    def __init__(self, page: Page) -> None:
        self.page: Page = page

    def goto(self) -> None:
        self.page.goto(f"{settings.base_url}/safety-tips")
