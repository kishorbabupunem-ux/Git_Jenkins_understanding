import pytest
from playwright.sync_api import expect
from pages.browser_pages import AlertsPopupsPage

@pytest.mark.smoke
@pytest.mark.regression
@pytest.mark.alerts
def test_simple_confirmation_and_prompt_alerts(page):
    page.goto("https://testautomationpractice.blogspot.com/")
    alerts = AlertsPopupsPage(page)

    expect(page.get_by_role("heading", name="Alerts & Popups", exact=True)).to_be_visible()

    simple = alerts.button("Simple Alert")
    expect(simple).to_be_visible()
    def accept_simple_alert(dialog):
        assert dialog.message == "I am an alert box!"
        dialog.accept()

    page.once("dialog", accept_simple_alert)
    simple.click()

    confirm = alerts.button("Confirmation Alert")
    page.once("dialog", lambda dialog: dialog.accept())
    confirm.click()
    page.once("dialog", lambda dialog: dialog.dismiss())
    confirm.click()

    prompt = alerts.button("Prompt Alert")
    page.once("dialog", lambda dialog: dialog.accept("Kishor"))
    prompt.click()
    expect(alerts.prompt_result()).to_contain_text("Hello Kishor! How are you today?")

    page.once("dialog", lambda dialog: dialog.dismiss())
    prompt.click()
    expect(alerts.prompt_result()).to_contain_text("User cancelled the prompt.")

@pytest.mark.regression
@pytest.mark.alerts
def test_open_and_close_new_tab(page, context):
    page.goto("https://testautomationpractice.blogspot.com/")
    alerts = AlertsPopupsPage(page)
    new_tab_button = alerts.button("New Tab")
    expect(new_tab_button).to_be_visible()

    with context.expect_page() as page_info:
        new_tab_button.click()

    new_tab = page_info.value
    new_tab.wait_for_load_state()
    expect(new_tab).to_have_url("https://www.pavantestingtools.com/")
    page.bring_to_front()
    new_tab.close()
    expect(page).to_have_url("https://testautomationpractice.blogspot.com/")

@pytest.mark.regression
@pytest.mark.alerts
def test_prompt_alert_empty_input(page):
    page.goto("https://testautomationpractice.blogspot.com/")
    alerts = AlertsPopupsPage(page)

    def accept_empty_prompt(dialog):
        assert dialog.message == "Please enter your name:"
        dialog.accept("")

    page.once("dialog", accept_empty_prompt)
    alerts.button("Prompt Alert").click()
    expect(alerts.prompt_result()).to_be_visible()
