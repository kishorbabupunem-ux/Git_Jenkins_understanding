import os
os.makedirs('reports', exist_ok=True)
from datetime import datetime
import pytest
import allure

@pytest.fixture(autouse=True)
def log_test_start_end(request):
    print(f"\\nSTART: {request.node.name}")
    yield
    print(f"\\nEND: {request.node.name}")
    

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when != "call":
        return
    page = item.funcargs.get("page")
    if not page or page.is_closed():
        return

    os.makedirs("screenshots", exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    status = "PASSED" if report.passed else "FAILED"
    filename = f"{item.name}_{status}_{timestamp}.png"
    screenshot_path = os.path.join("screenshots", filename)

    try:
        page.screenshot(path=screenshot_path, full_page=True)
        allure.attach.file(
                screenshot_path,
                name=f"{item.name}_{status}_screenshot",
                attachment_type=allure.attachment_type.PNG,
            )
        print(f"\nTEST STATUS: {status}")
        print(f"SCREENSHOT: {screenshot_path}")
    except Exception as exc:
        # Do not hide the original test result if screenshot capture fails.
        print(f"\nScreenshot capture failed: {exc}")