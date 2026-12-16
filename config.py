"""Configuration constants for the test framework.

The site under test is set by --base-url (default in pytest.ini), so page
objects use paths relative to it. Only other hosts need a full URL here.
"""

# Paths, relative to --base-url
HOME_PATH = "/"
DOCS_PATH = "/docs/intro"

# Other applications
API_MOCKING_URL = "https://demo.playwright.dev/api-mocking/"

# Viewport
DEFAULT_VIEWPORT = {"width": 1920, "height": 1080}
