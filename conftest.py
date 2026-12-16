import logging
from pathlib import Path

import pytest
from playwright.sync_api import Page

from config import DEFAULT_VIEWPORT
from pages.docs_page import DocsPage
from pages.fruits_page import FruitsPage
from pages.home_page import HomePage

# Anchored to the project root, so the log lands here whatever the working directory
REPORTS_DIR = Path(__file__).parent / "reports"
REPORTS_DIR.mkdir(exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler(REPORTS_DIR / "test.log"),
        logging.StreamHandler(),
    ],
)


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {
        **browser_context_args,
        "viewport": DEFAULT_VIEWPORT,
    }


# `page` comes from pytest-playwright. Do not override it with browser.new_context():
# that skips the plugin's tracing, video, screenshots, base URL and context args.


@pytest.fixture
def home_page(page: Page) -> HomePage:
    """Home page, opened in a fresh browser context."""
    home = HomePage(page)
    home.open()
    return home


@pytest.fixture
def docs_page(page: Page) -> DocsPage:
    """Docs page, opened in a fresh browser context."""
    docs = DocsPage(page)
    docs.open()
    return docs


@pytest.fixture
def fruits_page(page: Page) -> FruitsPage:
    """Fruits demo page, not opened yet so tests can register mocks first."""
    return FruitsPage(page)
