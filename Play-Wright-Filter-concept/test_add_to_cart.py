from playwright.sync_api import expect
def test_add_to_cart(open_browser):
    page=open_browser
    page.goto("https://farm-pick-fiz2.vercel.app/frontend/pages/login.html")
    page.get_by_placeholder("Email").fill("test@gmail.com")
    page.get_by_placeholder("Password").fill("test123")
    page.get_by_role("button",name="Login").click()
    page.get_by_role("link",name="Shop",exact=True).first.click()
    carrot=page.locator(".card").filter(has_text="Sweet Carrots")
    carrot.locator(".add-cart-btn").click()
    beens=page.locator(".card").filter(has_text="Beens")
    beens.scroll_into_view_if_needed()
    beens.locator(".add-cart-btn").click()
    page.locator(".fa-solid.fa-cart-shopping").click()
    expect(page.get_by_text("Sweet Carrots")).to_be_visible()
    expect(page.get_by_text("Beens")).to_be_visible()
    

