from playwright.sync_api import Page
from config.config import BASE_URL, TIMEOUT


class BasePage:
    def __init__(self, page: Page):
        self.page = page
        self.page.set_default_timeout(TIMEOUT)

    def open_home(self):
        self.page.goto(BASE_URL, wait_until="domcontentloaded")

    def heading(self, name: str, exact: bool = True):
        return self.page.get_by_role("heading", name=name, exact=exact)
