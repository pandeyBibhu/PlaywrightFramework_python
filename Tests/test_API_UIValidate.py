from playwright.sync_api import expect, Expect, Page, Playwright
from Utilities import commonUtilities
from Utilities.test_APIUtil import ApiUtils
from Utilities.commonUtilities import Utilities
from Pages.LoginPage import loginPage
from Pages.DashboardPage import dashboard
from Pages.OrderPage import orderPage
import time


def test_validateOderIdCreatedViaApi(playwright: Playwright, page):
    api_utils = ApiUtils()
    fileUtils = Utilities()
    data = fileUtils.readFile()

    username = data["user_credentials"][0]["userEmail"]
    password = data["user_credentials"][0]["password"]

    orderId = api_utils.create_order(playwright)

    loginPage1 = loginPage(page)
    loginPage1.navigate(username, password)

    dash = dashboard(page)
    dash.Verifydashboard()

    print("Successfully loggedin")

    order = orderPage(page)
    order.verifyOrderDetails(orderId)
