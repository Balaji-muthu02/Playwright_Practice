import pytest 
from playwright.sync_api import sync_playwright

@pytest.fixture(scope="function")
def open_browser():
    with sync_playwright() as file:
        browser=file.chromium.launch(headless=False)
        tab=browser.new_page()
        yield tab
        browser.close()