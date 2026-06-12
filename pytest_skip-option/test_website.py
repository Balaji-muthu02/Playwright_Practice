import pytest

def test_open_youtube(open_browser):
    page=open_browser
    page.goto("https://www.youtube.com/")
    page.wait_for_timeout(3000)
    print("This is first test of youtube")
    assert "YouTube" in page.title()





@pytest.mark.skip(reason="This one work in progress")
def test_open_facebook(open_browser):
    page=open_browser
    page.goto("https://www.facebook.com/")
    page.wait_for_timeout()
    print("This one is under work in progress")
    assert "Facebook" in page.title()



\


def test_open_flibcard(open_browser):
    page=open_browser
    page.goto("https://www.flipkart.com/")
    page.wait_for_timeout(3000)
    title=page.title()
    print("This is third test of flipkart")
    assert "Shopping" in title or "Mobiles" in title

    
