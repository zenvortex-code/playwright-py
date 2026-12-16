import re

from playwright.sync_api import expect

from config import DOCS_PATH, HOME_PATH
from pages.home_page import HomePage


class TestHomePage:
    """Test suite for Playwright home page."""

    def test_home_page_title(self, home_page: HomePage):
        """Verify home page title contains expected text."""
        expect(home_page.page).to_have_title(re.compile("Playwright"))

    def test_home_page_url(self, home_page: HomePage):
        """Verify home page URL is correct (no unexpected redirect)."""
        expect(home_page.page).to_have_url(HOME_PATH)

    def test_navbar_visible(self, home_page: HomePage):
        """Verify navigation bar is visible."""
        expect(home_page.navbar).to_be_visible()

    def test_search_button_visible(self, home_page: HomePage):
        """Verify search button is visible."""
        expect(home_page.search_button).to_be_visible()

    def test_hero_title_visible(self, home_page: HomePage):
        """Verify hero title is visible and contains text."""
        expect(home_page.hero_title).to_be_visible()
        expect(home_page.hero_title).to_contain_text("Playwright")

    def test_get_started_button_visible(self, home_page: HomePage):
        """Verify Get Started button is visible."""
        expect(home_page.get_started_button).to_be_visible()

    def test_get_started_button_navigation(self, home_page: HomePage):
        """Verify clicking Get Started navigates to docs."""
        home_page.click_get_started()
        expect(home_page.page).to_have_url(DOCS_PATH)
