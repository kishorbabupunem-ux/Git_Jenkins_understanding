import json
from pathlib import Path
import pytest
from pages.form_page import DataEntryPage

DATA_FILE = Path(__file__).parents[1] / "test_data" / "form_data.json"

with DATA_FILE.open(encoding="utf-8") as file:
    FORM_DATA = json.load(file)

@pytest.mark.smoke
@pytest.mark.regression
@pytest.mark.forms
def test_data_entry_form(page):
    form = DataEntryPage(page)
    form.open_website()

    form.enter_personal_details(
        FORM_DATA["name"],
        FORM_DATA["email"],
        FORM_DATA["phone"],
        FORM_DATA["address"],
    )
    form.select_gender_male()
    form.select_days(FORM_DATA["days"])
    form.select_color(FORM_DATA["color"])
    form.select_animal(FORM_DATA["animal"])

    # Calendar date-picker interactions retained from your script.
    form.select_tomorrow_in_first_calendar()
    form.select_tomorrow_in_second_calendar()

    # Date-range inputs use ISO format (YYYY-MM-DD).
    form.fill_date_range(
        FORM_DATA["start_date"],
        FORM_DATA["end_date"],
    )
    form.submit_form()
    form.verify_result_visible()
