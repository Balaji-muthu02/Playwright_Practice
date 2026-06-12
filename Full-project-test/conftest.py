# ============================================
# conftest.py - Browser Setup
# ============================================

import pytest
import os
from playwright.sync_api import sync_playwright

# Screenshots save ஆக folder create பண்றோம்
os.makedirs("screenshots", exist_ok=True)

@pytest.fixture(scope="function")
def page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context(viewport={"width": 1280, "height": 720})
        page = context.new_page()
        yield page
        browser.close()


# Screenshot helper function - எல்லா test-லயும் use பண்ணலாம்
def take_screenshot(page, name):
    path = f"screenshots/{name}.png"
    page.screenshot(path=path)
    print(f"📸 Screenshot: {path}")