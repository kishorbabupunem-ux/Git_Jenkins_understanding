import re
import pytest
from playwright.sync_api import expect
from pages.navigation_pages import LinksVisitorsPage

@pytest.mark.smoke
@pytest.mark.regression
@pytest.mark.navigation
def test_laptop_links_and_error_link_sections(page):
    page.goto("https://testautomationpractice.blogspot.com/")
    links = LinksVisitorsPage(page)

    expect(page.get_by_role("heading", name="Laptop Links", exact=True)).to_be_visible()
    for name, url in [
        ("Apple", "https://www.apple.com/"),
        ("Lenovo", "https://www.lenovo.com/"),
        ("Dell", "https://www.dell.com/"),
    ]:
        link = links.link(name)
        expect(link).to_be_visible()
        expect(link).to_be_enabled()
        expect(link).to_have_attribute("href", url)

    expect(page.get_by_role("heading", name="Broken Links", exact=True)).to_be_visible()
    for code in ["400", "401", "403", "404", "408", "500", "502", "503"]:
        expect(links.link(f"Errorcode {code}")).to_be_visible()

@pytest.mark.smoke
@pytest.mark.regression
@pytest.mark.navigation
def test_visitors_count_and_graph(page):
    page.goto("https://testautomationpractice.blogspot.com/")
    links = LinksVisitorsPage(page)
    expect(page.get_by_role("heading", name="Visitors", exact=True)).to_be_visible()

    count = links.visitor_count()
    expect(count).to_be_visible()
    expect(count).to_have_text(re.compile(r"^\d{1,3}(,\d{3})*$"))

    graph = links.visitor_graph()
    expect(graph).to_be_visible()
    box = graph.bounding_box()
    assert box is not None
    assert box["width"] > 0 and box["height"] > 0
