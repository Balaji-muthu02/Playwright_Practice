import pytest
from playwright.sync_api import sync_playwright
@pytest.fixture(scope="function")
def open_firefox():
    with sync_playwright() as p:
        browser=p.firefox.launch(headless=False)
        page=browser.new_page()
        yield page
        browser.close()
        