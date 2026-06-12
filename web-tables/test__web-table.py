# from playwright.sync_api import Page
# def test_table(page : Page):
#     page.goto("https://rahulshettyacademy.com/seleniumPractise/#/offers")
#     rows=page.locator("table tbody tr")
#     for i in range(rows.count()):
#         column=rows.nth(i).locator("td")
#         name=column.nth(0).text_content()
#         if name=="Rice":
#             price=column.nth(1).text_content()
#             print("rice price is",price)




# Price > 30 irukura products


# from playwright.sync_api import Page
# def test_table(page : Page):
#     page.goto("https://rahulshettyacademy.com/seleniumPractise/#/offers")
#     rows=page.locator("table tbody tr")
#     for i in range(rows.count()):
#         column=rows.nth(i).locator("td")
#         name=column.nth(0).text_content()
#         price=int(column.nth(1).text_content())
#         if price>30:
#             print("all product name",name)


from playwright.sync_api import Page

def test_table(page :Page):
    page.goto("https://rahulshettyacademy.com/seleniumPractise/#/offers")
    rows=page.locator("table tbody tr")
    for i in range(rows.count()):
        column=rows.nth(i).locator("td")
        discount=int(column.nth(2).text_content())
        price=int(column.nth(1).text_content())
        name=column.nth(0).text_content()
        if discount>price:
            print(name)


