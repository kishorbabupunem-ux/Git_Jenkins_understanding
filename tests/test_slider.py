import pytest
from playwright.sync_api import expect
from pages.widget_pages import SliderPage

@pytest.mark.smoke
@pytest.mark.regression
@pytest.mark.widgets
def test_price_range_slider(page):
    page.goto("https://testautomationpractice.blogspot.com/")
    slider = SliderPage(page)

    expect(slider.slider()).to_be_visible()
    amount = slider.displayed_range()
    minimum, maximum = [part.strip().replace("$", "") for part in amount.split(" - ")]
    assert minimum == "75"
    assert maximum == "300"

    handles = slider.handles()
    assert handles.count() == 2
    handles.first.drag_to(slider.slider(), target_position={"x": 50, "y": 5})
    handles.last.drag_to(slider.slider(), target_position={"x": 200, "y": 5})
    updated = slider.displayed_range()
    assert " - " in updated
