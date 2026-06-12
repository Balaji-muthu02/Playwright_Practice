# from playwright.sync_api import Page
# def test_popup_alert(page:Page):
#     page.goto("https://rahulshettyacademy.com/AutomationPractice/")
#     #ithu alert meassage vantha "OK" click pantra function 
#     page.on("dialog",lambda dialog:dialog.accept())
#     page.get_by_role("button",name="Confirm").click()




# from playwright.sync_api import Page
# def test_popup_alert(page:Page):
#     page.goto("https://rahulshettyacademy.com/AutomationPractice/")
#     #ithu alert meassage vantha "CANCEL" click pantra function 
#     page.on("dialog",lambda dialog:dialog.dismiss())
#     page.get_by_role("button",name="Confirm").click()




from playwright.sync_api import Page
def test_popup_alert(page:Page):
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    #ithu alert meassage vantha ok click pantra function 
    page.on("dialog",lambda dialog:(print(dialog.message),dialog.accept()))
    page.get_by_role("button",name="Confirm").click()
     
