def test_farm_project(open_browser):
    page=open_browser
    page.goto("https://farm-pick-fiz2.vercel.app/frontend/pages/login.html")
    page.get_by_placeholder("Email").fill("kumar@gmail.com")
    page.get_by_placeholder("Password").fill("kumar123")
    page.get_by_role("button",name="Login").click()
    page.wait_for_url("**/Farmer-dashboard.html")
    page.get_by_role("button", name="Switch as User")
    page.wait_for_url("index.html")
    page.get_by_text_("Shop").click()
    page.wait_for_url("**/Shop.html")
    page.locator(".add-cart-btn").click()
    