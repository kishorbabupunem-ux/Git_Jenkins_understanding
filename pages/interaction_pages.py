from playwright.sync_api import expect
from pages.base_page import BasePage


class DynamicButtonPage(BasePage):
    def start(self):
        button = self.page.locator(".start")
        expect(button).to_be_visible()
        expect(button).to_be_enabled()
        button.click()
        stop = self.page.locator(".stop")
        expect(stop).to_be_visible()
        expect(stop).to_be_enabled()

    def stop(self):
        button = self.page.locator(".stop")
        expect(button).to_be_visible()
        button.click()


class MouseHoverPage(BasePage):
    def hover_menu(self):
        button = self.page.get_by_role("button", name="Point Me", exact=True)
        expect(button).to_be_visible()
        button.hover()
        menu = self.page.locator(".dropdown-content")
        expect(menu).to_be_visible()
        return menu


class DoubleClickPage(BasePage):
    def copy_text(self, value=None):
        field1 = self.page.locator("#field1")
        field2 = self.page.locator("#field2")
        if value is not None:
            field1.fill(value)
        self.page.get_by_role("button", name="Copy Text", exact=True).dblclick()
        expect(field2).to_have_value(field1.input_value())
        return field1.input_value(), field2.input_value()


class DragDropPage(BasePage):
    def perform_drag_drop(self):
        source = self.page.locator("#draggable")
        target = self.page.locator("#droppable")
        expect(source).to_be_visible()
        expect(target).to_be_visible()
        source.drag_to(target)
        expect(target).to_contain_text("Dropped!")
