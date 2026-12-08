from playwright.sync_api import Playwright;
from playwright.sync_api import Page,Expect,expect;
import time;


def test_PlaywrightBasicc(playwright:Playwright):
    # browser=playwright.chromium.launch();#this will run code in headless mode by default
    browser=playwright.chromium.launch(headless=False)#this will launch in headed mode where user can see the real execution
    context=browser.new_context();#open new context of browser i.e means a private browser incognito mode
    page=context.new_page();#will open new page
    page.goto("https://rahulshettyacademy.com/#/index")

def test_SecondTest(page:Page):
    page.goto("https://rahulshettyacademy.com/#/index");

def test_Corelocators(page:Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
   
    page.get_by_label("Username:").fill("rahulshettyacademy")
    page.get_by_label("Password:").fill("Learning@830$3mK2")
    page.get_by_role("combobox").select_option("consult")
    # page.get_by_label("terms").check();
    page.locator("#terms").check();
    page.get_by_role("link",name="terms")
    page.get_by_role("button",name="Sign In").click()
    # time.sleep(100);

def test_loginWithInvalidCredential(page:Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_label("Username:").fill("rahulshettyacademy")
    page.get_by_label("Password:").fill("Learning@830$3mK21")
    page.get_by_role("combobox").select_option("consult")
    # page.get_by_label("terms").check();
    page.locator("#terms").check();
    page.get_by_role("link",name="terms")
    page.get_by_role("button",name="Sign In").click()
    expect(page.get_by_text("Incorrect username/password.")).to_be_visible();
