
def test_open_farm(open_browser):
    page=open_browser
    page.goto("https://farm-pick-fiz2.vercel.app/frontend/pages/login.html")
    page.get_by_placeholder("Enter your email").fill("kumar@gmail.com")
    page.get_by_placeholder("Enter your password").fill("kumar123")
    page.get_by_role("button",name="Login").click()
    page.wait_for_url("https://farm-pick-fiz2.vercel.app/frontend/Farmer-Page/Farmer-dashboard.html")
    assert page.get_by_text("Welcome back, Farmer! ").is_visible()
    page.get_by_role("link",name="Products").click()
    assert page.get_by_text("Manage Products").is_visible()
    page.locator(".add-product-btn").click()
    assert page.get_by_text("Basic Information").is_visible()
    page.pause()
    

     
