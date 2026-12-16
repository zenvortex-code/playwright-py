FROM python:3.12-slim

# Install system dependencies
RUN apt-get update && apt-get install -y \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Install uv
COPY --from=ghcr.io/astral-sh/uv:latest /uv /usr/local/bin/uv

# Set working directory
WORKDIR /app

# Install the exact dependency versions from uv.lock
COPY pyproject.toml uv.lock ./
RUN uv sync --locked --no-cache

# Install Playwright browsers
RUN uv run playwright install --with-deps chromium

# Copy project files last, so code changes do not reinstall dependencies
COPY pytest.ini config.py conftest.py ./
COPY pages/ ./pages/
COPY tests/ ./tests/

# Run tests by default
CMD ["uv", "run", "pytest", "-v"]
