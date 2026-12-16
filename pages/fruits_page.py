from playwright.sync_api import Locator, Response

from config import API_MOCKING_URL
from pages.base_page import BasePage


class FruitsPage(BasePage):
    """Page object for the fruits API mocking demo page."""

    url = API_MOCKING_URL
    API_GLOB = "**/api/v1/fruits"

    @property
    def heading(self) -> Locator:
        return self.page.get_by_role("heading", name="Render a List of Fruits")

    @property
    def items(self) -> Locator:
        return self.page.get_by_role("listitem")

    def open_and_wait_for_api(self) -> Response:
        """Open the page and return the response of its GET /api/v1/fruits call."""
        with self.page.expect_response(self.API_GLOB) as response_info:
            self.open()
        return response_info.value
