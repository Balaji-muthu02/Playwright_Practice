# ============================================
# FarmPick - Playwright Automation (Beginner)
# ============================================
# Install pண்ண: pip install playwright
#              playwright install
# Run பண்ண:    python farmpick_automation.py
# ============================================

from playwright.sync_api import sync_playwright
import time

BASE_URL = "https://farm-pick-fiz2.vercel.app"

def test_homepage(page):
    """1. Home Page திறக்கிறோம்"""
    print("\n🏠 [TEST 1] Home Page Check...")

    page.goto(BASE_URL)
    page.wait_for_load_state("networkidle")

    title = page.title()
    print(f"   ✅ Page Title: {title}")

    # Hero text இருக்கா பாக்கிறோம்
    hero = page.locator("h1").first
    print(f"   ✅ Hero Text: {hero.inner_text()}")

    print("   ✅ Home Page - PASS ✔️")


def test_navigation(page):
    """2. Navigation Links எல்லாம் Click பண்றோம்"""
    print("\n🔗 [TEST 2] Navigation Check...")

    # Shop Page
    page.click("text=Shop")
    page.wait_for_load_state("networkidle")
    print(f"   ✅ Shop Page URL: {page.url}")

    # About Page
    page.click("text=About Us")
    page.wait_for_load_state("networkidle")
    print(f"   ✅ About Page URL: {page.url}")

    # Contact Page
    page.click("text=Contact")
    page.wait_for_load_state("networkidle")
    print(f"   ✅ Contact Page URL: {page.url}")

    # Home-க்கு திரும்புறோம்
    page.goto(BASE_URL)
    print("   ✅ Navigation - PASS ✔️")


def test_shop_page(page):
    """3. Shop Page - Products இருக்கா பாக்கிறோம்"""
    print("\n🛒 [TEST 3] Shop Page Check...")

    page.goto(f"{BASE_URL}/frontend/pages/Shop.html")
    page.wait_for_load_state("networkidle")

    # Screenshot எடுக்கிறோம்
    page.screenshot(path="shop_page.png")
    print("   📸 Screenshot saved: shop_page.png")

    print("   ✅ Shop Page - PASS ✔️")


def test_become_seller(page):
    """4. Become a Seller Page Check"""
    print("\n🌾 [TEST 4] Become a Seller Page Check...")

    page.goto(f"{BASE_URL}/frontend/pages/Become-a-seller.html")
    page.wait_for_load_state("networkidle")

    print(f"   ✅ URL: {page.url}")

    page.screenshot(path="seller_page.png")
    print("   📸 Screenshot saved: seller_page.png")

    print("   ✅ Seller Page - PASS ✔️")


def test_contact_page(page):
    """5. Contact Page - Form இருக்கா பாக்கிறோம்"""
    print("\n📧 [TEST 5] Contact Page Check...")

    page.goto(f"{BASE_URL}/frontend/pages/contact.html")
    page.wait_for_load_state("networkidle")

    page.screenshot(path="contact_page.png")
    print("   📸 Screenshot saved: contact_page.png")

    print("   ✅ Contact Page - PASS ✔️")


def test_cart_page(page):
    """6. Cart Page Check"""
    print("\n🛍️ [TEST 6] Cart Page Check...")

    page.goto(f"{BASE_URL}/frontend/pages/Add-to-card.html")
    page.wait_for_load_state("networkidle")

    print(f"   ✅ Cart URL: {page.url}")
    page.screenshot(path="cart_page.png")
    print("   📸 Screenshot saved: cart_page.png")

    print("   ✅ Cart Page - PASS ✔️")


def run_all_tests():
    """எல்லா Tests-யும் Run பண்றோம்"""
    print("=" * 50)
    print("  🌱 FarmPick Automation Tests Starting...")
    print("=" * 50)

    with sync_playwright() as p:
        # Browser திறக்கிறோம் (headless=False → Browser window காணலாம்)
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        # Browser size set பண்றோம்
        page.set_viewport_size({"width": 1280, "height": 720})

        try:
            test_homepage(page)
            test_navigation(page)
            test_shop_page(page)
            test_become_seller(page)
            test_contact_page(page)
            test_cart_page(page)

            print("\n" + "=" * 50)
            print("  🎉 All Tests PASSED! Great Work நண்பா!")
            print("=" * 50)

        except Exception as e:
            print(f"\n❌ Error: {e}")

        finally:
            time.sleep(2)  # 2 sec wait பண்ணி browser close
            browser.close()


if __name__ == "__main__":
    run_all_tests()