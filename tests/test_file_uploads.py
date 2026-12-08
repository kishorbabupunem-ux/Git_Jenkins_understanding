import pytest
from pathlib import Path
from playwright.sync_api import expect
from pages.browser_pages import FileUploadPage

UPLOAD_DIR = Path(__file__).parents[1] / "test_data" / "uploads"

@pytest.mark.smoke
@pytest.mark.regression
@pytest.mark.uploads
def test_single_file_upload(page):
    page.goto("https://testautomationpractice.blogspot.com/")
    upload = FileUploadPage(page)
    file_path = UPLOAD_DIR / "sample-upload.pdf"
    result = upload.upload_single(file_path)
    assert result.strip()

@pytest.mark.regression
@pytest.mark.uploads
def test_multiple_file_upload(page):
    page.goto("https://testautomationpractice.blogspot.com/")
    upload = FileUploadPage(page)
    file_paths = [
        UPLOAD_DIR / "sample-one.txt",
        UPLOAD_DIR / "sample-two.txt",
    ]
    result = upload.upload_multiple(file_paths)
    assert result.strip()
