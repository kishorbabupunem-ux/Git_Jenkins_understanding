from datetime import date, timedelta
from playwright.sync_api import expect
from pages.base_page import BasePage


class DataEntryPage(BasePage):
    def open_website(self):
        self.open_home()
        expect(self.heading("Automation Testing Practice")).to_be_visible()

    def enter_personal_details(self, name, email, phone, address):
        self.page.locator("#name").fill(name)
        self.page.locator("#email").fill(email)
        phone_field = self.page.get_by_role("textbox", name="Phone")
        if phone_field.count() == 0:
            phone_field = self.page.locator('input[placeholder="Phone"]')
        phone_field.fill(phone)
        address_field = self.page.locator("#textarea")
        if address_field.count() == 0:
            address_field = self.page.locator("textarea").first
        address_field.fill(address)

    def select_gender_male(self):
        self.page.get_by_label("Male", exact=True).check()

    def select_days(self, days):
        for day in days:
            self.page.get_by_label(day, exact=True).check()

    def select_color(self, value):
        self.page.locator("#colors").select_option(value=value)

    def select_animal(self, value):
        self.page.locator("#animals").select_option(value=value)

    def _select_calendar_date(self, selector, target_date):
        self.page.locator(selector).click()
        locator = self.page.locator(
            f'td[data-year="{target_date.year}"]'
            f'[data-month="{target_date.month - 1}"] '
            f'a[data-date="{target_date.day}"]'
        )
        expect(locator).to_be_visible()
        locator.click()

    def select_tomorrow_in_first_calendar(self):
        self._select_calendar_date("#datepicker", date.today() + timedelta(days=1))

    def select_tomorrow_in_second_calendar(self):
        self._select_calendar_date("#txtDate", date.today() + timedelta(days=1))

    def fill_date_range(self, start_date, end_date):
        self.page.get_by_placeholder("Start Date").fill(start_date)
        self.page.get_by_placeholder("End Date").fill(end_date)

    def submit_form(self):
        button = self.page.locator(".submit-btn")
        expect(button).to_be_visible()
        expect(button).to_be_enabled()
        button.click()

    def verify_result(self):
        expect(self.page.locator("#result")).to_be_visible()

    def verify_result_visible(self):
        expect(self.page.locator("#result")).to_be_visible()
