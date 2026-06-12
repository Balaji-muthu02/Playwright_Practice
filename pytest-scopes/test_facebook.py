def test_open_facebook(open_browser):
    page=open_browser
    page.goto("https://www.facebook.com/")
    page.wait_for_timeout(3000)
    assert "Facebook" in page.title()


