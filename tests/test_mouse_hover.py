import pytest
from playwright.sync_api import expect
from pages.interaction_pages import MouseHoverPage

@pytest.mark.smoke
@pytest.mark.regression
@pytest.mark.interactions
def test_mouse_hover_dropdown_open_close(page):
    page.goto("https://testautomationpractice.blogspot.com/")
    hover = MouseHoverPage(page)
    menu = hover.hover_menu()
    assert menu.inner_text().strip()
    page.get_by_role("heading", name="Mouse Hover", exact=True).hover()
    expect(menu).not_to_be_visible()
