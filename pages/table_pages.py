import re
from pages.base_page import BasePage
from playwright.sync_api import expect


class StaticTablePage(BasePage):
    TABLE = 'table[name="BookTable"]'

    def table(self):
        return self.page.locator(self.TABLE)

    def book_names(self):
        return self.page.locator(f'{self.TABLE} tr td:nth-child(1)').all_inner_texts()

    def author_names(self):
        return self.page.locator(f'{self.TABLE} tr td:nth-child(2)').all_inner_texts()

    def prices(self):
        values = self.page.locator(f'{self.TABLE} tr td:nth-child(4)').all_inner_texts()
        return [int(value.strip()) for value in values]


class DynamicTablePage(BasePage):
    TABLE = "#taskTable"

    def rows(self):
        return self.page.locator(f"{self.TABLE} tr")

    def headers(self):
        return self.page.locator("#headers")

    def cell_texts(self, column):
        return self.page.locator(f"{self.TABLE} tr td:nth-child({column})").all_inner_texts()

    def summary_value(self, css):
        return self.page.locator(css).inner_text()


class PaginationTablePage(BasePage):
    TABLE = "#productTable"

    def go_to_page(self, number):
        self.page.locator(f'//li//a[normalize-space()="{number}"]').click()
        expect(self.page.locator(self.TABLE)).to_be_visible()

    def rows(self):
        return self.page.locator(f"{self.TABLE} tr")

    def product_row(self, product):
        return self.page.locator(
            f'//table[@id="productTable"]//tr[td[2]="{product}"]'
        )

    def select_product(self, product):
        checkbox = self.product_row(product).locator('input[type="checkbox"]')
        checkbox.check()
        expect(checkbox).to_be_checked()
