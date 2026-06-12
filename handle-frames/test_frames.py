from playwright.sync_api import Page,expect

def test_frames(page:Page):
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    page_frame=page.frame_locator("#courses-iframe")
    page_frame.get_by_role("link",name="Courses",exact=True).click()
    expect(page_frame.locator("body")).to_contain_text("Browse products")

