import pytest
from playwright.sync_api import expect
from pages.interaction_pages import DoubleClickPage


@pytest.mark.smoke
@pytest.mark.regression
@pytest.mark.interactions
def test_double_click_copy_default_text(page):
    page.goto("https://testautomationpractice.blogspot.com/")
    expect(page.locator("#field1")).to_have_value("Hello World!")
    expect(page.locator("#field2")).to_be_empty()
    first, second = DoubleClickPage(page).copy_text()
    assert first == second == "Hello World!"

@pytest.mark.smoke
@pytest.mark.regression
@pytest.mark.interactions
def test_double_click_copy_updated_text(page):
    page.goto("https://testautomationpractice.blogspot.com/")
    first, second = DoubleClickPage(page).copy_text("My New")
    assert first == second == "My New"
