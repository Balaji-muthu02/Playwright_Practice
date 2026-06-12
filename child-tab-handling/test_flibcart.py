from playwright.sync_api import Page,expect

def test_child_tab(page : Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    with page.expect_popup() as new_page:
        page.locator(".blinkingText").first.click()
        child_tab=new_page.value
        child_tab.get_by_role("link",name="Home").click()

     

