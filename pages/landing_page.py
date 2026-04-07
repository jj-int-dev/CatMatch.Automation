from playwright.sync_api import Page
from utils.config import settings


class LandingPage:
    def __init__(self, page: Page) -> None:
        self.page: Page = page

    def goto(self) -> None:
        self.page.goto(settings.base_url)

    def open_theme_menu(self) -> None:
        self.page.click("button:has-text('Theme'), button:has-text('Modo')")

    def choose_dark_theme(self) -> None:
        self.page.click("button:has-text('Dark'), button:has-text('Oscuro')")

    def choose_light_theme(self) -> None:
        self.page.click("button:has-text('Light'), button:has-text('Claro')")

    def open_language_menu(self) -> None:
        self.page.click("button:has-text('Language'), button:has-text('Idioma')")

    def choose_english(self) -> None:
        self.page.click("button:has-text('English')")

    def choose_spanish(self) -> None:
        self.page.click("button:has-text('Español')")
