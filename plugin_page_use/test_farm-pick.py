from playwright.sync_api import expect,Page


def test_my_website(page : Page):
     
    page.goto("https://farm-pick-fiz2.vercel.app/frontend/pages/login.html")
    page.get_by_placeholder("Email").fill("kumar@gmail.com")
    page.get_by_placeholder("Password").fill("kumar123")
    page.get_by_role("button",name="Login").click()
    page.wait_for_url("**/Farmer-dashboard.html")
    page.get_by_role("button",name="Switch as user").click()
    page.wait_for_url("**/index.html")
    page.get_by_role("Navigation").get_by_role("link",name="Shop").click()
    
    page.wait_for_url("**/Shop.html")
    page.locator(".add-cart-btn").first.wait_for()
    page.locator(".add-cart-btn").first.click()
    expect(page.get_by_text("Product Added to cart!")).to_be_visible(timeout=5000)




#this one is firfox browser testing
def test_my_website(open_firefox):
    page=open_firefox
    page.goto("https://farm-pick-fiz2.vercel.app/frontend/pages/login.html")
    page.get_by_placeholder("Email").fill("kumar@gmail.com")
    page.get_by_placeholder("Password").fill("kumar123")
    page.get_by_role("button",name="Login").click()
    page.wait_for_url("**/Farmer-dashboard.html")
    page.get_by_role("button",name="Switch as user").click()
    page.wait_for_url("**/index.html")
    page.get_by_role("Navigation").get_by_role("link",name="Shop").click()
    
    page.wait_for_url("**/Shop.html")
    page.locator(".add-cart-btn").first.wait_for()
    page.locator(".add-cart-btn").first.click()
    expect(page.get_by_text("Product Added to cart!")).to_be_visible(timeout=5000)


