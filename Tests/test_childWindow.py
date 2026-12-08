from playwright.sync_api import Playwright, Page, Expect, expect
import time

import pytest


def test_PlaywrightBasicc(playwright: Playwright):
    # browser=playwright.chromium.launch();#this will run code in headless mode by default
    browser = playwright.chromium.launch(
        headless=False
    )  # this will launch in headed mode where user can see the real execution
    context = browser.new_context()
    # open new context of browser i.e means a private browser incognito mode
    page = context.new_page()
    # will open new page
    page.goto("https://rahulshettyacademy.com/#/index")


@pytest.mark.smoke
def test_ValidateChildWindowItems(page: Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    with page.expect_popup() as childWindow:
        linkPageLocator = page.locator(".blinkingText").filter(
            has_text="Free Access to InterviewQues/ResumeAssistance/Material"
        )
        linkPageLocator.click()
        childPage = childWindow.value
        text = childPage.locator(".red").inner_text()
        print("\n", text, "\n")
        words = text.split("at")
        email = words[1].strip().split(" ")[0]
        assert email == "mentor@rahulshettyacademy.com"
