import pytest
from playwright.sync_api import expect
from pages.widget_pages import ShadowDomPage

@pytest.mark.smoke
@pytest.mark.regression
@pytest.mark.widgets
def test_shadow_dom_text_input_and_checkbox(page):
    page.goto("https://testautomationpractice.blogspot.com/")
    shadow = ShadowDomPage(page)

    expect(page.get_by_role("heading", name="ShadowDOM", exact=True)).to_be_visible()
    expect(page.locator("#shadow_content")).to_be_visible()
    expect(page.locator("#nested_shadow_host")).to_be_visible()

    blog = page.locator("#shadow_host").get_by_role("link", name="Blog", exact=True)
    expect(blog).to_be_visible()
    expect(blog).to_have_attribute("href", "https://www.pavantestingtools.com/")
    expect(page.get_by_role("link", name="Youtube", exact=True)).to_be_visible()

    text_input = shadow.shadow_input()
    expect(text_input).to_be_visible()
    text_input.fill("Kishor")
    expect(text_input).to_have_value("Kishor")

    checkbox = shadow.shadow_checkbox()
    checkbox.check()
    expect(checkbox).to_be_checked()
    checkbox.uncheck()
    expect(checkbox).not_to_be_checked()

@pytest.mark.smoke
@pytest.mark.regression
@pytest.mark.widgets
@pytest.mark.uploads
def test_shadow_dom_file_upload(page):
    from pathlib import Path

    page.goto("https://testautomationpractice.blogspot.com/")
    shadow = ShadowDomPage(page)
    upload = shadow.shadow_upload()
    expect(upload).to_be_attached()
    expect(upload).to_be_enabled()

    # Actual file location on your computer
    sample_file = (
            Path(__file__).parents[1]
            / "test_data"
            / "uploads"
            / "sample-one.txt"
    )

    assert sample_file.exists(), f"File not found: {sample_file}"

    # Upload file
    upload.set_input_files(str(sample_file))

    # Verify browser's file input value
    expect(upload).to_have_value(
        r"C:\fakepath\sample-one.txt"
    )
