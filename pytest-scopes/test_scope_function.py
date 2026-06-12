import pytest
from playwright.sync_api import sync_playwright
def test_open_facebook(open_browser):
    tab=open_browser
    tab.goto("https://www.youtube.com/")
    tab.wait_for_timeout(5000)
    assert "YouTube" in tab.title()
