import pytest
from playwright.sync_api import expect
from pages.table_pages import StaticTablePage

@pytest.mark.smoke
@pytest.mark.regression
@pytest.mark.tables
def test_static_book_table_data(page):
    page.goto("https://testautomationpractice.blogspot.com/")
    table = StaticTablePage(page)

    expect(page.get_by_role("heading", name="Static Web Table")).to_be_visible()
    expect(table.table()).to_be_visible()

    headers = page.locator('table[name="BookTable"] th')
    assert headers.count() == 4

    rows = page.locator('table[name="BookTable"] tr')
    assert rows.count() == 7

    books = table.book_names()
    authors = table.author_names()
    assert len(books) == 6
    assert len(authors) == 6
    assert "Learn Selenium" in books
    assert "Mukesh" in authors
    assert authors.count("Mukesh") == 2

    selenium_subjects = page.locator(
        '//table[@name="BookTable"]//tr//td[3][normalize-space()="Selenium"]'
    )
    assert selenium_subjects.count() == 2

    java_row = page.locator('//table[@name="BookTable"]//tr[td[1]="Learn Java"]')
    assert java_row.locator("td").nth(3).inner_text().strip() == "500"

    prices = table.prices()
    assert max(prices) == 3000

    duplicate_authors = {author for author in authors if authors.count(author) > 1}
    print("Duplicate authors:", duplicate_authors)
