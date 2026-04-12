from playwright.sync_api import Page


class AuthenticatedPage:
    def __init__(self, page: Page) -> None:
        self.page: Page = page

    def click_sign_out(self) -> None:
        self.page.click("button:has-text('Sign Out'), button:has-text('Cerrar Sesión')")
