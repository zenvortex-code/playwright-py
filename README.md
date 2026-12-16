# playwright-py

Playwright + pytest test framework for https://playwright.dev/ 

## Project Structure

```
playwright-py/
├── pages/              # Page Object Model classes
│   ├── base_page.py   # Base class with common methods
│   ├── home_page.py   # Home page object
│   ├── docs_page.py   # Docs page object
│   └── fruits_page.py # API mocking demo page object
├── tests/              # Test suites
│   ├── test_home_page.py
│   ├── test_docs_page.py
│   └── test_api.py    # Network sync and API mocking
├── config.py           # Configuration constants
├── conftest.py         # pytest fixtures
├── pytest.ini          # pytest configuration
└── reports/            # Test results (git-ignored)
```

## Setup & Run

### Local Setup

```bash
# Install dependencies
uv sync

# Install Playwright browsers
uv run playwright install

# Run tests (generates HTML report automatically)
uv run pytest

# Run with headed mode
uv run pytest --headed

# Run specific test file
uv run pytest tests/test_home_page.py -v

# View HTML report (generated after any test run)
open reports/index.html  # macOS
start reports/index.html # Windows
xdg-open reports/index.html # Linux
```

HTML reports are automatically generated at `reports/index.html` on every test run.

### Docker Setup

```bash
# Build and run tests
docker-compose up --build

# Run tests and keep reports
docker-compose up

# Clean up
docker-compose down
```

## Test Reports

### HTML Reports

HTML reports are automatically generated at `reports/index.html` on every test run (both local and CI).

**Local:**
Simply run `uv run pytest` and open `reports/index.html` in your browser.

**GitHub Pages:**
View reports online at: `https://zenvortex-code.github.io/playwright-py/`

### Playwright Traces

Playwright automatically generates test artifacts in `./test-results/` directory:
- **Traces** - Interactive timeline of test execution
- **Videos** - Screen recordings of tests
- **Screenshots** - Images captured during tests

**View traces locally:**
```bash
uv run playwright show-trace test-results/<test-name>/trace.zip
```

**GitHub Actions:**
Download artifacts from workflow run to analyze with Playwright trace viewer

## Configuration

- **Site under test:** `--base-url` in `pytest.ini`, or on the command line: `uv run pytest --base-url=https://...`
- **Page paths, demo app URL and viewport size:** `config.py`
- **Tracing, video and screenshots:** `pytest.ini`

## GitHub Actions

Tests run automatically on push/PR to main branch.

**HTML Reports:**
- Automatically published to GitHub Pages from the main branch (pull requests only upload artifacts)
- View at: `https://zenvortex-code.github.io/playwright-py/`

**Setup GitHub Pages:**
1. Go to repository Settings → Pages
2. Set source to "Deploy from a branch"
3. Select the `gh-pages` branch and the `/ (root)` folder (the first workflow run on main creates the branch)

**Artifacts:**
- Test traces, videos, and screenshots are uploaded as workflow artifacts
- Download from Actions tab to analyze with `uv run playwright show-trace trace.zip`

## Requirements

- Python 3.10+
- uv (package manager)
- Docker (optional)
