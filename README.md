<<<<<<< HEAD
# Test Automation Practice – Integrated Pytest + Playwright POM

This package integrates the uploaded standalone automation scripts into a Pytest/POM structure. The original standalone `sync_playwright()` browser-launch pattern is replaced with the `page` and `context` fixtures supplied by `pytest-playwright`.

## Included sections

- Data Entry Form
- Dynamic Start/Stop Button
- Dynamic Web Table
- Footer Links
- Form Sections 1–3
- Laptop Links, Broken Links and Visitors
- Mouse Hover
- Pagination Web Table
- Scrolling Dropdown and Mobile Labels
- Shadow DOM
- Price Slider
- Static Book Table
- SVG Elements
- Wikipedia Search
- Alerts, Prompts and New Tab
- Single and Multiple File Upload
- Double Click
- Drag and Drop

## Setup (Windows PowerShell)

```powershell
python -m venv .venv
.venv\\Scripts\\Activate.ps1
pip install -r requirements.txt
playwright install chromium firefox webkit
```

## Run one test

```powershell
pytest tests/test_data_entry_form.py::test_data_entry_form --browser chromium --headed
```

## Run all tests in Chromium

```powershell
pytest tests/ --browser chromium --headed
```

## Run all three browser engines

```powershell
pytest tests/ --browser chromium --browser firefox --browser webkit
```

## Retry and parallel execution

```powershell
pytest tests/ --browser chromium --reruns 2 -n 1 --headed
```

Use `-n 1` while debugging. Increase workers only after the suite is stable. Parallel runs can increase load and make dynamic widgets less predictable.

## Artifacts

`pytest.ini` enables:
- Pytest HTML report at `reports/pytest-report.html`
- Allure result files at `reports/allure-results`
- Trace retention on failure
- Video retention on failure
- Playwright output directory `test-results`

The `conftest.py` hook captures a full-page screenshot after each test call, on both PASS and FAIL, and attaches it to Allure and (when supported) pytest-html.

To record trace and video for every test, run:

```powershell
pytest tests/ --browser chromium --headed --tracing on --video on --output test-results
```

Open a trace archive using:

```powershell
playwright show-trace "path\\to\\trace.zip"
```

## Allure

Install the Allure command-line tool separately, then:

```powershell
allure serve reports/allure-results
```

## Notes requiring local setup

1. File upload cases use the sample files in `test_data/uploads`. They are portable replacements for the personal absolute file paths in the uploaded scripts.
2. The uploaded `ShadowDom.py` used a local image path. This integrated suite tests Shadow DOM text and checkbox interactions; add a portable file upload scenario if you want to exercise that shadow-root upload control.
3. Some website widgets display changing values. Dynamic table assertions validate the presence and units of values rather than hard-coding transient CPU/memory readings.
4. Confirm live DOM selectors if the website changes. The integrated suite is based on the selectors and scenarios in the uploaded scripts.
5. `pytest.ini` cannot express JavaScript Playwright projects or CI environment conditionals directly. Browser selection, retries and worker count remain CLI options in Python Pytest.
=======
# Git_Jenkins_understanding
Practical learning and hands-on implementation of Git, GitHub, and Jenkins for QA Automation. Covers Git commands, repository management, branching, merging, pull requests, Jenkins setup, Freestyle projects, Pipeline jobs, and CI/CD integration for executing Python Playwright and Pytest automation scripts.
>>>>>>> 28856cb3ea8614a833ad7251ba1a679b611e0117
