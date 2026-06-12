from playwright.sync_api import Page 

def test_flibcart(page :Page):
    page.goto("https://www.flipkart.com/")
    page.get_by_role("textbox",name="Search for Products, Brands and More").fill("watch")
    page.keyboard.press("Enter")



























# from playwright.sync_api import Page, expect
# import re

# def test_flibcart(page: Page):
#     page.goto("https://www.flipkart.com/")

     
#     search_box = page.get_by_role("textbox", name="Search for Products, Brands")
#     search_box.fill("watch")
#     search_box.press("Enter")

    
#     products = page.locator("a[href*='/p/']")
#     expect(products.first).to_be_visible()

#     with page.context.expect_page() as new_page_info:
#         products.first.click()

#     new_page = new_page_info.value

     
#     if new_page.locator("button:has-text('✕')").is_visible():
#         new_page.locator("button:has-text('✕')").click()

#     # 🛒 Add to cart ONLY
#     add_to_cart = new_page.locator("button:has-text('Add to Cart'), button:has-text('ADD TO CART')")

#     if add_to_cart.is_visible():
#         add_to_cart.click()

#         # ✅ verify cart ONLY here
#         expect(new_page).to_have_url(re.compile("cart"))
#         expect(new_page.get_by_text("My Cart")).to_be_visible()

#     else:
#         print("Add to Cart not available → skipping cart validation")







 




   
     
    
