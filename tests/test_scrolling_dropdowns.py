import pytest
from playwright.sync_api import expect
from pages.widget_pages import ScrollingDropdownPage

@pytest.mark.smoke
@pytest.mark.regression
@pytest.mark.widgets
def test_scrolling_dropdown_and_mobile_labels(page):
    page.goto("https://testautomationpractice.blogspot.com/")
    expect(page.get_by_role("heading", name="Scrolling DropDown", exact=True)).to_be_visible()

    dropdown = ScrollingDropdownPage(page)
    dropdown.select_item("Item 67")

    # Keyboard interaction retained from the uploaded script.
    combo = page.locator("#comboBox")
    combo.last.click()
    combo.last.press("ArrowDown")
    combo.last.press("ArrowDown")
    combo.last.press("Enter")

    expect(page.get_by_role("heading", name="Mobile Labels", exact=True)).to_be_visible()
    for selector in ["#samsung", "#realme", "#moto"]:
        expect(page.locator(selector)).to_be_visible()
