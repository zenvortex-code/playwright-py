from playwright.sync_api import Page, expect

from pages.fruits_page import FruitsPage


def test_list_matches_initial_api_response(fruits_page: FruitsPage) -> None:
    """UI + network sync: the rendered list mirrors the API payload."""
    response = fruits_page.open_and_wait_for_api()
    assert response.ok, f"Initial fruits request failed: {response.status}"
    names = [item["name"] for item in response.json()]
    assert names, "API returned no fruits"

    expect(fruits_page.items).to_have_text(names)


def test_mocked_response_replaces_list_data(page: Page, fruits_page: FruitsPage) -> None:
    """Mock a successful response and verify only the mocked data is shown."""
    mocked = [{"name": "Strawberry", "id": 21}]
    page.route(FruitsPage.API_GLOB, lambda route: route.fulfill(json=mocked))

    fruits_page.open()

    expect(fruits_page.items).to_have_text(["Strawberry"])


def test_api_failure_crashes_the_app(page: Page, fruits_page: FruitsPage) -> None:
    """HTTP 500 from the API: documents a known defect of the demo app.

    The app ignores the status code and treats the error body as a list, so it
    throws and React removes the whole page. Waiting for that error first makes
    sure the app has handled the response before the page is checked; an empty
    list on its own would also match a page that is still loading.
    """
    page.route(
        FruitsPage.API_GLOB,
        lambda route: route.fulfill(status=500, json={"error": "Database unavailable"}),
    )

    with page.expect_event("pageerror") as error_info:
        fruits_page.open()

    assert "map is not a function" in error_info.value.message
    expect(fruits_page.heading).to_have_count(0)
    expect(fruits_page.items).to_have_count(0)
