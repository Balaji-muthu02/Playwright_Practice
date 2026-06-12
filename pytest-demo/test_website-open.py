import pytest
from playwright.sync_api import sync_playwright
@pytest.fixture
def open_browser():
    with sync_playwright() as new:
        browser=new.chromium.launch(headless=False)
        tab=browser.new_page()
        yield tab
        browser.close()
def test_login_page(open_browser):
    tab=open_browser
    tab.goto("https://www.facebook.com/")
    tab.wait_for_timeout(3000)
    assert "Facebook" in tab.title()