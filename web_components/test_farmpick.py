def test_farm_pick(open_browser):
    page=open_browser
    page.goto("https://farm-pick-fiz2.vercel.app/frontend/pages/login.html")
    page.get_by_placeholder("Email").fill("venkat@gmail.com")
    page.get_by_placeholder("Password").fill("venkat123")
    page.get_by_role("button",name="Login").click()
    
    
    assert "FarmPick" in page.title()