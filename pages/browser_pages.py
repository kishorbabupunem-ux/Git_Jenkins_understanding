from playwright.sync_api import expect
from pages.base_page import BasePage


class AlertsPopupsPage(BasePage):
    def button(self, name):
        return self.page.get_by_role("button", name=name, exact=True)

    def prompt_result(self):
        return self.page.locator("#demo")


class FileUploadPage(BasePage):
    def upload_single(self, file_path):
        self.page.locator("#singleFileInput").set_input_files(str(file_path))
        self.page.get_by_role("button", name="Upload Single File").click()
        result = self.page.locator("#singleFileStatus")
        expect(result).to_be_visible()
        return result.inner_text()

    def upload_multiple(self, file_paths):
        self.page.locator("#multipleFilesInput").set_input_files(
            [str(path) for path in file_paths]
        )
        self.page.get_by_role("button", name="Upload Multiple Files").click()
        result = self.page.locator("#multipleFilesStatus")
        expect(result).to_be_visible()
        return result.inner_text()


class FormSectionsPage(BasePage):
    def enter_and_submit(self, section_number, value):
        field = self.page.locator(f"#input{section_number}")
        button = self.page.locator(f"#btn{section_number}")
        field.fill(value)
        expect(field).to_have_value(value)
        button.click()
