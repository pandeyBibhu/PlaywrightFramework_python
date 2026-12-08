from playwright.sync_api import Playwright, Page, expect, Route
import pytest
from Pages.LoginPage import loginPage
from Pages.DashboardPage import dashboard
from Pages.OrderPage import orderPage
import time

from Utilities.commonUtilities import Utilities

mockedResponse = {"data": [], "message": "No Orders"}

filedata = Utilities()
data = filedata.readFile()
userCredentialsList = data["user_credentials"]


def inspect_Response(route: Route):
    route.fulfill(status=200, json=mockedResponse)


@pytest.mark.smoke
@pytest.mark.parametrize("user_Credentials", userCredentialsList)
def test_verifyInterceptingTheResponse(page: Page, user_Credentials):
    page.goto("https://rahulshettyacademy.com/client")
    page.route(
        "https://rahulshettyacademy.com/api/ecom/order/get-orders-for-customer/*",
        inspect_Response,
    )

    loginPage1 = loginPage(page)
    loginPage1.navigate(user_Credentials["userEmail"], user_Credentials["password"])

    dash = dashboard(page)
    dash.Verifydashboard()

    order = orderPage(page)
    order.orderAvailablityOnOrdersPage()
