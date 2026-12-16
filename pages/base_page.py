import logging

from playwright.sync_api import Page


class BasePage:
    """Base page object.

    Deliberately small: Playwright locators already wait before acting, and
    tests check state with the retrying `expect(...)` assertions.
    """

    url: str

    def __init__(self, page: Page):
        self.page = page
        self.logger = logging.getLogger(self.__class__.__name__)

    def open(self) -> None:
        """Open the page. Relative URLs are resolved against --base-url."""
        self.logger.info("Opening %s", self.url)
        self.page.goto(self.url)
