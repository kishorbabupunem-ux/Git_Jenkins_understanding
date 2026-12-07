from playwright.sync_api import expect
from pages.base_page import BasePage


class FooterPage(BasePage):
    FOOTER = "#PageList1"

    def footer_link(self, name):
        return self.page.locator(self.FOOTER).get_by_role("link", name=name, exact=True)


class LinksVisitorsPage(BasePage):
    def link(self, name):
        return self.page.get_by_role("link", name=name, exact=True)

    def visitor_count(self):
        return self.page.locator("#Stats1_totalCount")

    def visitor_graph(self):
        return self.page.locator("#Stats1_sparklinespan")


class WikipediaSearchPage(BasePage):
    SEARCH_INPUT = "#Wikipedia1_wikipedia-search-input"
    SEARCH_BUTTON = ".wikipedia-search-button"
    RESULTS = "#Wikipedia1_wikipedia-search-results"

    def search(self, text):
        self.page.locator(self.SEARCH_INPUT).fill(text)
        self.page.locator(self.SEARCH_BUTTON).click()
        return self.page.locator(self.RESULTS)
