import pytest
from playwright.sync_api import expect
from pages.widget_pages import SvgPage

@pytest.mark.smoke
@pytest.mark.regression
@pytest.mark.widgets
def test_svg_shapes_and_viewport(page):
    page.goto("https://testautomationpractice.blogspot.com/")
    svg = SvgPage(page)

    expect(page.get_by_role("heading", name="SVG Elements", exact=True)).to_be_visible()
    expect(svg.svg_container()).to_be_visible()

    svgs = page.locator("svg")
    circle = page.locator("svg circle")
    rectangle = page.locator("svg rect")
    polygon = page.locator("svg polygon")

    expect(svgs.first).to_have_attribute("width", "30")
    expect(svgs.first).to_have_attribute("height", "30")
    expect(circle).to_be_visible()
    expect(rectangle).to_have_attribute("width", "24")
    expect(rectangle).to_have_attribute("height", "15")
    expect(polygon).to_be_visible()

    page.set_viewport_size({"width": 800, "height": 600})
    expect(svgs.first).to_be_visible()
    assert page.evaluate("window.innerWidth") == 800
    assert page.evaluate("window.innerHeight") == 600
