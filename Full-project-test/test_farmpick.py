# ============================================
# test_farmpick.py - FarmPick Full Tests
# Run: pytest test_farmpick.py -v -s
# ============================================

from playwright.sync_api import expect
from conftest import take_screenshot


BASE_URL = "https://farm-pick-fiz2.vercel.app"


# ─────────────────────────────────────────
# TEST 1 : Account Create
# ─────────────────────────────────────────
# def test_register(page):
#     print("\n🔐 [TEST 1] Account Create...")

#     page.goto(f"{BASE_URL}/frontend/pages/register.html")
#     page.wait_for_load_state("networkidle")
#     take_screenshot(page, "01_register_page")

#     page.get_by_placeholder("Enter your name").fill("playwright")
#     page.get_by_placeholder("Enter your email").fill("all@gmail.com")
#     page.get_by_placeholder("Create a password").fill("play123")
#     take_screenshot(page, "02_register_filled")

#     page.get_by_role("button", name="Sign Up").click()
#     page.wait_for_load_state("networkidle")
#     take_screenshot(page, "03_register_success")

#     print("✅ Account Created!")


# ─────────────────────────────────────────
# TEST 2 : Login → Shop → Add to Cart → Quantity Increase → Buy
# ─────────────────────────────────────────
def test_login_shop_and_buy(page):
    print("\n🛒 [TEST 2] Login → Shop → Buy...")

    # Login
    page.goto(f"{BASE_URL}/frontend/pages/login.html")
    page.get_by_placeholder("Enter your email").fill("all@gmail.com")
    page.get_by_placeholder("Enter your password").fill("play123")
    take_screenshot(page, "04_login_filled")

    page.get_by_role("button", name="Login").click()
    page.wait_for_url("**/index.html")
    take_screenshot(page, "05_login_success")
    print("✅ Login Success")

    # Shop Page
    page.get_by_role("link", name="Shop", exact=True).first.click()
    page.wait_for_url("**/Shop.html")
    page.wait_for_load_state("networkidle")
    take_screenshot(page, "06_shop_page")
    print("✅ Shop Page Loaded")

    # Product Add to Cart
    carrot = page.locator(".card").filter(has_text="Sweet Carrots")
    carrot.locator(".add-cart-btn").click()
    take_screenshot(page, "07_carrot_added")
    print("✅ Sweet Carrots Added to Cart")

    # Cart Page
    page.locator(".fa-solid.fa-cart-shopping").click()
    page.wait_for_url("**/Add-to-card.html")
    page.wait_for_load_state("networkidle")
    take_screenshot(page, "08_cart_page")
    print("✅ Cart Page Loaded")

 

    # Checkout
    page.get_by_role("button", name="Proceed to Checkout").click()
    page.wait_for_url("**/Checkout.html")
    take_screenshot(page, "10_checkout_page")
    print("✅ Checkout Page Loaded")

      

    # Fill Details
    page.get_by_placeholder("Enter your full name").fill("allplaywright")
    page.get_by_placeholder("98765 43210").fill("9489863240")
    page.get_by_placeholder("House No, Street Name, Area").fill("Tenkasi")
    page.get_by_placeholder("e.g. Chennai").fill("Tamilnadu")
    page.get_by_placeholder("600001").fill("600002")
    page.locator('input[name="pay-method"][value="GPAY"]').check()
    take_screenshot(page, "11_checkout_filled")
    print("✅ Checkout Details Filled")

    # Order Place
    page.get_by_role("button", name="Confirm Order").click()
    take_screenshot(page, "12_order_success")
    expect(page.get_by_text("Congratulations", exact=False)).to_be_visible()
    print("✅ Order Placed! 🎉")


# ─────────────────────────────────────────
# TEST 3 : Contact Page → Form Fill → Send
# ─────────────────────────────────────────
def test_contact_form(page):
    print("\n📧 [TEST 3] Contact Form...")

    # Login
    page.goto(f"{BASE_URL}/frontend/pages/login.html")
    page.get_by_placeholder("Email").fill("all@gmail.com")
    page.get_by_placeholder("Password").fill("play123")
    page.get_by_role("button", name="Login").click()
    page.wait_for_url("**/index.html")
    print("✅ Login Success")

    # Contact Page - nth(0) = navbar link மட்டும்
    page.get_by_role("link", name="Contact").nth(0).click()
    page.wait_for_url("**/contact.html")
    take_screenshot(page, "13_contact_page")
    print("✅ Contact Page Loaded")

    # Form Fill
    page.get_by_placeholder("Your full Name").fill("allplaywright")
    page.get_by_placeholder("Your@email.com").fill("play@gmail.com")
    page.get_by_placeholder("Brief description of your inquiry").fill("Order Query")
    page.get_by_placeholder("Please provide details about your inquiry...").fill(
        "Hi FarmPick Team! I need help with my recent order. Please contact me. Thank you!"
    )
    take_screenshot(page, "14_contact_filled")
    print("✅ Contact Form Filled")

    page.get_by_role("button", name="Send Message").click()
    take_screenshot(page, "15_contact_sent")
    print("✅ Message Sent! 🎉")


# ─────────────────────────────────────────
# TEST 4 : Become a Seller → 4 Step Form
# ─────────────────────────────────────────
def test_become_seller(page):
    print("\n🌾 [TEST 4] Become a Seller...")

    page.goto(f"{BASE_URL}/frontend/pages/Become-a-seller.html")
    page.wait_for_load_state("networkidle")
    take_screenshot(page, "16_seller_page")
    print("✅ Seller Page Loaded")

    # Start Application
    page.get_by_role("button", name="Start Application").click()
    take_screenshot(page, "17_seller_form_opened")
    print("✅ Application Form Opened")

    # Step 1 - Bio Info
    page.get_by_placeholder("E.g., Green Valley Organic Farm").fill("allplaywright Organic Farm")
    page.get_by_placeholder("E.g., Coimbatore, Tamil Nadu").fill("Tenkasi, Tamil Nadu")
    page.get_by_placeholder("Phone Number (WhatsApp Preferred)").fill("9489863240")
    take_screenshot(page, "18_seller_step1")
    page.get_by_role("button", name="Next: Identity").click()
    print("✅ Step 1 Done")

    # Step 2 - Identity
    page.get_by_placeholder("12-digit Aadhaar Number").fill("1234 5678 9012")
    take_screenshot(page, "19_seller_step2")
    page.get_by_role("button", name="Next: Farm Photos").click()
    print("✅ Step 2 Done")

    # Step 3 - Farm Intro
    page.get_by_placeholder("https://example.com/farm-photo.jpg").fill(
        "https://images.unsplash.com/photo-1500651230702-0e2d8a49d4ad?w=800"
    )
    page.get_by_placeholder("What do you grow?").fill(
        "Fresh organic tomatoes, carrots, beans. No pesticides used."
    )
    take_screenshot(page, "20_seller_step3")
    page.get_by_role("button", name="Next: Agreement").click()
    print("✅ Step 3 Done")

    # Step 4 - Agreement & Submit
    page.get_by_role("checkbox").check()
    take_screenshot(page, "21_seller_step4")
    page.get_by_role("button", name="Submit Application").click()
    take_screenshot(page, "22_seller_submitted")

    expect(page.get_by_text("Application Under Review", exact=False)).to_be_visible()
    print("✅ Seller Application Submitted! 🎉")


# # ─────────────────────────────────────────
# # TEST 5 : Admin Login → Seller Approvals → Approve
# # ─────────────────────────────────────────
# def test_admin_approve_seller(page):
#     print("\n👨‍💼 [TEST 5] Admin → Approve Seller...")

#     # Admin Login
#     page.goto(f"{BASE_URL}/frontend/pages/login.html")
#     page.get_by_placeholder("Enter your email").fill("admin@farmpick.com")
#     page.get_by_placeholder("Enter your password").fill("password123")
#     take_screenshot(page, "23_admin_login")
#     page.get_by_role("button", name="Login").click()
#     page.wait_for_load_state("networkidle")
#     take_screenshot(page, "24_admin_dashboard")
#     print("✅ Admin Login Done")

#     # Seller Approvals Page
#     page.get_by_role("link", name="Seller Approvals").click()
#     page.wait_for_load_state("networkidle")
#     take_screenshot(page, "25_seller_approvals_page")
#     print("✅ Seller Approvals Page Loaded")

#     # Approve பண்றோம்
#     page.get_by_role("button", name="Approve").first.click()
#     page.wait_for_load_state("networkidle")
#     take_screenshot(page, "26_seller_approved")
#     print("✅ Seller Approved! 🎉")


# # ─────────────────────────────────────────
# # TEST 6 : Farmer Login → Add New Product
# # ─────────────────────────────────────────
# def test_farmer_add_product(page):
#     print("\n🌱 [TEST 6] Farmer Login → Add Product...")

#     # Farmer Login (approved seller account)
#     page.goto(f"{BASE_URL}/frontend/pages/login.html")
#     page.get_by_placeholder("Email").fill("play@gmail.com")
#     page.get_by_placeholder("Password").fill("play123")
#     take_screenshot(page, "27_farmer_login")
#     page.get_by_role("button", name="Login").click()
#     page.wait_for_load_state("networkidle")
#     take_screenshot(page, "28_farmer_home")
#     print("✅ Farmer Login Done")

#     # Farmer Dashboard / Product Page
#     page.get_by_role("link", name="Products").click()
#     page.wait_for_load_state("networkidle")
#     take_screenshot(page, "29_farmer_dashboard")
#     print("✅ Farmer Dashboard Loaded")

#     page.get_by_role("button", name="Add Product").click()
#     page.wait_for_load_state("networkidle")
#     take_screenshot(page, "32_product_added")

#     # # Add Product Button
#     # page.get_by_role("button", name="Add Product").click()
#     # take_screenshot(page, "30_add_product_form")
#     # print("✅ Add Product Form Opened")

#     # Product Details Fill
     

#     # Product Name
#     page.get_by_placeholder("e.g., Organic Tomatoes").fill("Tomato")

#     # Product Description
#     page.get_by_placeholder("Describe your product in detail...").fill("Fresh organic tomatoes")

#     # Sub Category
#     page.get_by_placeholder("e.g., Red Tomatoes").fill("Red Tomato")

#     # Price per Unit
#     page.get_by_placeholder("999").fill("120")

#     # Available Stock
#     page.get_by_placeholder("100").fill("50")

#     # Minimum Order Quantity
#     page.get_by_placeholder("1").fill("2")

#     # Discount %
#     page.get_by_placeholder("10").fill("5")

#     # Harvest Date
#     page.get_by_placeholder("dd - mm - yyyy").first.fill("10-04-2026")

#     # Expiry Date
#     page.get_by_placeholder("dd - mm - yyyy").nth(1).fill("20-04-2026")

#     # Image URL
#     page.get_by_placeholder("https://images.unsplash.com/photo-1546094096-0df4bcaaa337?w=500")\
#         .fill("https://example.com/image.jpg")

#     # Checkbox (Organic Certified)
#     page.get_by_text("This product is Organic Certified").click()

#     # Add Product Button
#     page.get_by_role("button", name="ADD PRODUCT").click()
#     take_screenshot(page, "31_product_filled")
#     print("✅ Product Details Filled")

#     page.get_by_role("button", name="ADD PRODUCT").click()
#     page.wait_for_load_state("networkidle")
#     take_screenshot(page, "32_product_added")

#     # Submit
     

#     expect(page.get_by_text("Product added", exact=False)).to_be_visible()
#     print("✅ Product Added Successfully! 🎉")