import pytest
from playwright.sync_api import expect
from pages.table_pages import PaginationTablePage

@pytest.mark.smoke
@pytest.mark.regression
@pytest.mark.tables
def test_pagination_table_and_product_selection(page):
    page.goto("https://testautomationpractice.blogspot.com/")
    table = PaginationTablePage(page)

    expect(page.get_by_role("heading", name="Pagination Web Table")).to_be_visible()
    expect(page.locator("#productTable")).to_be_visible()

    headers = page.locator('//table[@id="productTable"]//th')
    assert headers.count() == 4
    assert [headers.nth(i).inner_text().strip() for i in range(headers.count())] == [
        "ID", "Name", "Price", "Select"
    ]

    smartphone = table.product_row("Smartphone")
    expect(smartphone).to_be_visible()
    assert smartphone.locator("td").nth(2).inner_text().strip() == "$10.99"
    table.select_product("Smartphone")

    for page_number in [2, 3, 4, 1]:
        table.go_to_page(page_number)
        expect(table.rows().first).to_be_visible()

    table.select_product("Smartphone")
    table.select_product("Laptop")
