import pytest
from playwright.sync_api import expect
from pages.browser_pages import FormSectionsPage

@pytest.mark.smoke
@pytest.mark.regression
@pytest.mark.forms
def test_three_independent_form_sections(page):
    page.goto("https://testautomationpractice.blogspot.com/")
    form = FormSectionsPage(page)

    expect(page.get_by_role("heading", name="Form", exact=True)).to_be_visible()
    for section, value in [(1, "section01"), (2, "section02"), (3, "section03")]:
        expect(page.get_by_role("heading", name=f"Section {section}", exact=True)).to_be_visible()
        expect(page.locator(f"#para{section}")).to_be_visible()
        form.enter_and_submit(section, value)
        expect(page.locator(f"#input{section}")).to_have_value(value)

    for section, value in [(1, "section01"), (2, "section02"), (3, "section03")]:
        expect(page.locator(f"#input{section}")).to_have_value(value)
