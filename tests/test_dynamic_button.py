import pytest
from pages.interaction_pages import DynamicButtonPage


@pytest.mark.smoke
@pytest.mark.regression
@pytest.mark.interactions
def test_dynamic_start_stop_button(page):
    page.goto("https://testautomationpractice.blogspot.com/")
    dynamic = DynamicButtonPage(page)
    for _ in range(5):
        dynamic.start()
        dynamic.stop()
