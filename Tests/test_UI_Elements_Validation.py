from playwright.sync_api import Playwright,Page,Expect,expect;
import time;

def test_PlaywrightBasicc(playwright:Playwright):
    # browser=playwright.chromium.launch();#this will run code in headless mode by default
    browser=playwright.chromium.launch(headless=False)#this will launch in headed mode where user can see the real execution
    context=browser.new_context();#open new context of browser i.e means a private browser incognito mode
    page=context.new_page();#will open new page
    page.goto("https://rahulshettyacademy.com/#/index")


def test_UIChecks(page:Page):
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    expect(page.get_by_placeholder("Type to Select Countries")).to_be_visible();
    isCountry=page.get_by_placeholder("Type to Select Countries").fill("India");
    expect(page.get_by_placeholder("Hide/Show Example")).to_be_visible();
    page.get_by_role("button",name="Hide").click();
    expect(page.get_by_placeholder("Hide/Show Example")).to_be_hidden();

def test_handlingAlerts(page:Page):
    page.goto("https://rahulshettyacademy.com/AutomationPractice/");
    page.on("dialog",lambda dialog:dialog.accept());
    page.get_by_role("button",name="Confirm").click();
    time.sleep(10);
    
def test_handlingFrames(page:Page):
    page.goto("https://rahulshettyacademy.com/AutomationPractice/");
    pageFrame=page.frame_locator("#courses-iframe");
    pageFrame.get_by_role("link",name="All Access plan").click()
    expect(pageFrame.locator("body")).to_contain_text("All Access Subscription");
    time.sleep(10);

def test_handlingWebTables(page:Page):
   #check the price of rice is 37
    page.goto("https://rahulshettyacademy.com/seleniumPractise/#/offers"); 
    priceColValue=0;
    for index in range(page.locator("th").count()):
        if page.locator("th").nth(index).filter(has_text="Price").count()>0:
            priceColValue=index;
            print(f"price column value is {priceColValue}")
            break; 
    riceRow=page.locator("tr").filter(has_text="Rice")
    expect(riceRow.locator("td").nth(priceColValue)).to_have_text("37")
    print("Successfull")
                  
def test_HandleMouseHover(page:Page):
    page.goto("https://rahulshettyacademy.com/AutomationPractice/");
    page.locator("#mousehover").hover();
    time.sleep(4)
    page.get_by_role("link",name="Top").click();   

