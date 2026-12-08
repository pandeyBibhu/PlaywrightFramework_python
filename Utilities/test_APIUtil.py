from playwright.sync_api import Playwright, expect, Expect, Page


class ApiUtils:
    payload = {
        "orders": [{"country": "India", "productOrderedId": "6960eae1c941646b7a8b3ed3"}]
    }

    def getToken(self, playwright: Playwright):
        payload = {
            "userEmail": "bibhupandey763@gmail.com",
            "userPassword": "J2k5yrscs@12",
        }
        api_request_context = playwright.request.new_context(
            base_url="https://rahulshettyacademy.com/"
        )
        response = api_request_context.post(
            "/api/ecom/auth/login",
            data=payload,
            headers={"Content-Type": "application/json"},
        )
        assert response.ok
        responseBody = response.json()
        token = responseBody["token"]
        print("\n", token, "\n")
        return token

    def create_order(self, playwright: Playwright):
        api_request_context = playwright.request.new_context(
            base_url="https://rahulshettyacademy.com/"
        )
        response = api_request_context.post(
            "/api/ecom/order/create-order",
            headers={
                "Content-Type": "application/json",
                "Authorization": self.getToken(playwright),
            },
            data=self.payload,
        )
        assert response.ok
        responseBody = response.json()
        return responseBody["orders"][0]
