from playwright.sync_api import expect
from pages.base_page import BasePage


class ScrollingDropdownPage(BasePage):
    def select_item(self, item_text):
        combo = self.page.locator("#comboBox")
        expect(combo).to_be_visible()
        combo.click()
        option = self.page.get_by_text(item_text, exact=True)
        option.scroll_into_view_if_needed()
        option.click()


class SliderPage(BasePage):
    def slider(self):
        return self.page.locator(".ui-slider")

    def handles(self):
        return self.page.locator(".ui-slider-handle")

    def displayed_range(self):
        return self.page.locator("#amount").input_value()


class SvgPage(BasePage):
    def svg_container(self):
        return self.page.locator(".svg-container")


class ShadowDomPage(BasePage):
    def shadow_input(self):
        return self.page.locator("#shadow_host input[type='text']")

    def shadow_checkbox(self):
        return self.page.locator("#shadow_host input[type='checkbox']")

    def shadow_upload(self):
        return self.page.locator("#shadow_host input[type='file']")
