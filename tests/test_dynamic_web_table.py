import re
import pytest
from playwright.sync_api import expect
from pages.table_pages import DynamicTablePage

@pytest.mark.smoke
@pytest.mark.regression
@pytest.mark.tables
def test_dynamic_web_table_data(page):
    page.goto("https://testautomationpractice.blogspot.com/")
    table = DynamicTablePage(page)

    expect(page.get_by_role("heading", name="Dynamic Web Table")).to_be_visible()
    expect(table.headers()).to_be_visible()
    expect(page.locator("#taskTable")).to_be_visible()

    rows = table.rows()
    assert rows.count() >= 2
    for index in range(rows.count()):
        expect(rows.nth(index)).to_be_visible()

    process_names = table.cell_texts(1)
    assert any("Chrome" in name for name in process_names)
    assert any("Firefox" in name for name in process_names)

    for selector, unit in [
        (".chrome-cpu", "%"),
        (".firefox-memory", "MB"),
        (".chrome-network", "Mbps"),
        (".firefox-disk", "MB/s"),
    ]:
        value = table.summary_value(selector)
        assert unit in value, f"Expected {unit} in {selector}: {value}"

    cpu_values = table.cell_texts(5)
    numeric_cpu = [
        float(re.search(r"\d+(?:\.\d+)?", value).group())
        for value in cpu_values if re.search(r"\d+(?:\.\d+)?", value)
    ]
    assert numeric_cpu
    print("Highest CPU:", max(numeric_cpu))
