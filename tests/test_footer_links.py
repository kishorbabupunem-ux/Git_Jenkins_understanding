import pytest
from playwright.sync_api import expect
from pages.navigation_pages import FooterPage

@pytest.mark.smoke
@pytest.mark.regression
@pytest.mark.navigation
@pytest.mark.parametrize(
    ("link_name", "expected_url"),
    [
        ("Home", "https://testautomationpractice.blogspot.com/"),
        ("Hidden Elements & AJAX", "https://testautomationpractice.blogspot.com/p/gui-elements-ajax-hidden.html"),
        ("Download Files", "https://testautomationpractice.blogspot.com/p/download-files_25.html"),
    ],
)
def test_footer_navigation_links(page, link_name, expected_url):
    page.goto("https://testautomationpractice.blogspot.com/")
    footer = FooterPage(page)
    expect(page.get_by_role("heading", name="Footer Links", exact=True)).to_be_visible()
    link = footer.footer_link(link_name)
    expect(link).to_be_visible()
    link.click()
    expect(page).to_have_url(expected_url)
