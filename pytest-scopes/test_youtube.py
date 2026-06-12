def test_open_youtube(open_browser):
    page=open_browser
    page.goto("https://www.youtube.com/")
    page.wait_for_timeout(3000)
    assert "YouTube" in page.title()