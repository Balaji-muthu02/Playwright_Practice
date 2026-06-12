import pytest
from playwright.sync_api import sync_playwright

@pytest.fixture(scope="function")
def open_browser():
    with sync_playwright() as new_browser:
        browser=new_browser.chromium.launch(headless=False)
        page=browser.new_page()
        yield page
        browser.close()
        