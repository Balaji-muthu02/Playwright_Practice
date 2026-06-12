from playwright.sync_api import expect


def test_login(open_browser):
    page=open_browser
    page.goto("https://farm-pick-fiz2.vercel.app/frontend/pages/login.html")

    # login 

    page.get_by_placeholder("Email").fill("test@gmail.com")
    page.get_by_placeholder("Password").fill("test123")
    page.get_by_role("button",name="Login").click()

    #Add-to-cart


    page.wait_for_url("**/index.html")
    page.get_by_role("link",name="Shop",exact=True).first.click()
    page.wait_for_url("**/Shop.html")
    carrot=page.locator(".card ").filter(has_text="Sweet Carrots")
    carrot.locator(".add-cart-btn").click()
    beens=page.locator(".card").filter(has_text="Beens")
    beens.locator(".add-cart-btn").click()

    #Check Add-to-cart-page and buy product


    page.locator(".fa-solid.fa-cart-shopping").click()
    page.wait_for_url("**/Add-to-card.html")
    page.get_by_role("button",name="Proceed to Checkout").click()
    page.wait_for_url("**/Checkout.html")
    page.locator("#full-name").fill("Balaji")
    page.locator("#phone").fill("9489863240")
    page.locator("#address").fill("Tenkasi")
    page.locator("#city").fill("Tamilnadu")
    page.locator("#pincode").fill("600002")
    page.locator('input[name="pay-method"][value="GPAY"]').check()
    page.get_by_role("button",name="Confirm Order").click()
    toast=expect (page.get_by_text("Congratulations! Your Order has been placed successfully!",exact=False)).to_be_visible()
    

    












    
     