from playwright.sync_api import sync_playwright

import pytest


@pytest.fixture(scope="function")

def open_browser():
    with sync_playwright() as new:
        browser=new.chromium.launch(headless=False)
        page=browser.new_page()
        yield page
        browser.close()

    
