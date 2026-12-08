import pytest
from pages.interaction_pages import DragDropPage


@pytest.mark.smoke
@pytest.mark.regression
@pytest.mark.interactions
def test_drag_and_drop_widget(page):
    page.goto("https://testautomationpractice.blogspot.com/")
    DragDropPage(page).perform_drag_drop()
