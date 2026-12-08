import playwright
from playwright.sync_api import Playwright, Page, Route, expect
import pytest
from requests import post
from Utilities.test_APIUtil import ApiUtils
from Utilities.commonUtilities import Utilities
import time

filedata = Utilities()
data = filedata.readFile()
userCredentialsList = data["user_credentials"]


def intercept_request(route: Route):
    route.continue_(
        url="https://rahulshettyacademy.com/api/ecom/order/get-orders-details?id=6b113e5cf1e24e33a3dd",
    )


@pytest.mark.parametrize("user_Credentials", userCredentialsList)
def test_InterceptRequest(page: Page, user_Credentials):
    page.goto("https://rahulshettyacademy.com/client")
    page.route(
        "https://rahulshettyacademy.com/api/ecom/order/get-orders-details?id=*",
        intercept_request,
    )
    page.get_by_placeholder("email@example.com").fill(user_Credentials["userEmail"])
    page.get_by_placeholder("enter your passsword").fill(user_Credentials["password"])
    page.locator("#login").click()
    page.get_by_role("button", name="ORDERS").click()
    page.get_by_role("button", name="View").first.click()
    text = page.locator(".blink_me")
    print(text.text_content())
    time.sleep(2)
    expect(text).to_have_text("You are not authorize to view this order")


def test_sessionStorage(playwright: Playwright, page: Page):
    api_utils = ApiUtils()
    getToken = api_utils.getToken(playwright)
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.add_init_script(f"""localStorage.setItem('token','{getToken}')""")
    page.goto("https://rahulshettyacademy.com/client")
    page.get_by_role("button", name="ORDERS").click()
    time.sleep(2)
    expect(page.get_by_text("Your Orders")).to_be_visible()
