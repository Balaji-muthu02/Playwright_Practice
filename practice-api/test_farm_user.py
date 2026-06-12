from playwright.sync_api import sync_playwright

import requests
# import json

class TestGetUser:
    # def test_get_user(self):
    #     api=requests.get("http://127.0.0.1:8000/users")
    #     res=api.json()

    #     print("Status Code:", api.status_code)
    #     print("Response Time:", api.elapsed.total_seconds(), "seconds")

    #     assert api.status_code==200
    #     assert api.elapsed.total_seconds()<3 

    #     print(res)

    def test_post_user(self):
        url="http://127.0.0.1:8000"
        payload={
            "name":"apitesting",
            "email":"testingapi@gmail.com",
            "password":"api123",
            "role":"customer",
            "farmer_id":0
        }
        api=requests.post(f"{url}/users",json=payload)
         
        print("Status Code:", api.status_code)
        print("Response Time:", api.elapsed.total_seconds(), "seconds")
        
        assert api.status_code in [201, 200]
        assert api.elapsed.total_seconds() <3
        response=api.json()

        assert "name" in response
        assert "email" in response
        assert "password" in response
        assert "farmer_id" in response
        assert "role" in response


        assert response["name"]==payload["name"]
        assert response["email"]==payload["email"]
        assert response["role"]==payload["role"]
        assert response["farmer_id"]==payload["farmer_id"]
        assert response["password"]==payload["password"]

        print(response["id"])



    def test_put_api():
        url="http://127.0.0.1:8000"
        user_id=14
        new_details={
            "name" : "ash",
            "email" : "ash@gmail.com",
            "role" : "customer",
            "farmer_id" : 0

        }
        api=requests.put(f"{url}/users/{user_id}",json=new_details)

        assert api.status_code == 200
        assert api.elapsed.total_seconds() <3

        response=api.json()

        assert response["name"]==new_details["name"]

        print(response)

 
 #user data va update pantrathukku approm get pantrom validation panna

        get_data=requests.get(f"{url}/users/{user_id}")
        res=get_data.json()

        assert get_data.status_code==200
        assert res["name"]==new_details["name"]
        assert res["email"] == new_details["email"]
        assert res["role"] == new_details["role"]

        print(res)

    def test_delete_user():
        url="http://127.0.0.1:8000"
        user_id=14
        api=requests.delete(f"{url}/users/{user_id}")
        assert api.status_code in [200, 204], "this api come with correct status code"
        assert api.elapsed.total_seconds() <3 , "this api come before 3 sec"
        data=api.json()
        

        id=14
        get_user=requests.get(f"{url}/users/{id}",json=id)
        assert get_user.status_code == 404, "user deleted successfully"






       




    

        