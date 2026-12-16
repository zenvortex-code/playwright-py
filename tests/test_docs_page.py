import re

from playwright.sync_api import expect

from config import DOCS_PATH
from pages.docs_page import DocsPage


class TestDocsPage:
    """Test suite for Playwright documentation page."""

    def test_docs_page_title(self, docs_page: DocsPage):
        """Verify docs page title contains expected text."""
        expect(docs_page.page).to_have_title(re.compile("Playwright"))

    def test_docs_page_url(self, docs_page: DocsPage):
        """Verify docs page URL is correct (no unexpected redirect)."""
        expect(docs_page.page).to_have_url(DOCS_PATH)

    def test_sidebar_visible(self, docs_page: DocsPage):
        """Verify sidebar is visible."""
        expect(docs_page.sidebar).to_be_visible()

    def test_main_content_visible(self, docs_page: DocsPage):
        """Verify main content area is visible."""
        expect(docs_page.main_content).to_be_visible()

    def test_page_title_visible(self, docs_page: DocsPage):
        """Verify page title is visible."""
        expect(docs_page.page_title).to_be_visible()

    def test_installation_link_visible(self, docs_page: DocsPage):
        """Verify Installation link is present."""
        expect(docs_page.installation_link).to_be_visible()

    def test_writing_tests_link_visible(self, docs_page: DocsPage):
        """Verify Writing tests link is present."""
        expect(docs_page.writing_tests_link).to_be_visible()
