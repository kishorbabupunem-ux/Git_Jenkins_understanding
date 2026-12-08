import pytest
from playwright.sync_api import expect
from pages.navigation_pages import WikipediaSearchPage

@pytest.mark.smoke
@pytest.mark.regression
@pytest.mark.navigation
def test_wikipedia_search_valid_empty_and_special_characters(page):
    page.goto("https://testautomationpractice.blogspot.com/")
    search = WikipediaSearchPage(page)

    expect(page.get_by_role("heading", name="Tabs")).to_be_visible()
    field = page.locator(search.SEARCH_INPUT)
    button = page.locator(search.SEARCH_BUTTON)
    expect(field).to_be_visible()
    expect(field).to_be_enabled()
    expect(button).to_be_visible()
    expect(button).to_be_enabled()

    results = search.search("Kishor")
    expect(results).to_be_visible()

    page.reload()
    results = search.search("")
    expect(results).to_be_visible()
    expect(results).to_have_text("Please enter text to search.")

    results = search.search("@#$@#")
    expect(results).to_be_visible()
