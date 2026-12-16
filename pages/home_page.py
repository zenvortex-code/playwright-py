from playwright.sync_api import Locator

from config import HOME_PATH
from pages.base_page import BasePage


class HomePage(BasePage):
    """Page object for Playwright home page."""

    url = HOME_PATH

    @property
    def get_started_button(self) -> Locator:
        return self.page.get_by_role("link", name="Get started")

    @property
    def search_button(self) -> Locator:
        return self.page.get_by_role("button", name="Search")

    @property
    def docs_link(self) -> Locator:
        return self.navbar.get_by_role("link", name="Docs", exact=True)

    @property
    def api_link(self) -> Locator:
        return self.navbar.get_by_role("link", name="API", exact=True)

    @property
    def hero_title(self) -> Locator:
        return self.page.get_by_role("heading", level=1)

    @property
    def navbar(self) -> Locator:
        return self.page.get_by_role("navigation", name="Main")

    def click_get_started(self) -> None:
        """Click the Get Started button."""
        self.logger.info("Clicking Get Started button")
        self.get_started_button.click()

    def click_docs(self) -> None:
        """Click the Docs link."""
        self.logger.info("Clicking Docs link")
        self.docs_link.click()

    def click_api(self) -> None:
        """Click the API link."""
        self.logger.info("Clicking API link")
        self.api_link.click()
