from playwright.sync_api import sync_playwright
import pytest
import json
import requests

class TestApiTesting:
    def test_get_api(self):
        res=requests.get("https://automationexercise.com/api/brandsList")
        new=json.loads(res.content)
        print(new["brands"])

    
        # if res.status_code==200:
        #     print(res.content)
        # else:
        #     print("Invalid response")
    


    def test_get_api2(self):
        new=requests.get("https://automationexercise.com/api/productsList")
        res=json.loads(new.content)
        if new.status_code==200:
            print(res["products"])
        else:
            print("something wrong")


    def test_post_api(self):
        request_body={"search_product" : "tshirt"}
        new=requests.post("https://automationexercise.com/api/searchProduct",data=request_body)
        res=json.loads(new.content)
        print(res)
        if new.status_code==200:
            print("Ok")
        else:
            print("something wrong")

        
