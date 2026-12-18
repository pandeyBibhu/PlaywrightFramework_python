# Import Playwright classes and assertion helpers used in this test module.
from playwright.sync_api import Playwright, Page, Expect, expect

# Import time so the test examples can pause for a fixed number of seconds.
import time


# Define a test that receives Playwright's entry-point object through pytest fixtures.
def test_PlaywrightBasicc(playwright: Playwright):
    # Launch Chromium in headed mode so browser execution is visible.
    browser = playwright.chromium.launch(headless=False)
    # Create an isolated browser context for the test session.
    context = browser.new_context()
    # Open a new page inside the browser context.
    page = context.new_page()
    # Navigate the page to the Rahul Shetty Academy home page.
    page.goto("https://rahulshettyacademy.com/#/index")


# Define a test that receives an existing Playwright page fixture.
def test_UIChecks(page: Page):
    # Navigate to the page that contains the UI elements being validated.
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    # Locate the country input by placeholder text and verify it is visible.
    expect(page.get_by_placeholder("Type to Select Countries")).to_be_visible()
    # Fill the country input with India.
    isCountry = page.get_by_placeholder("Type to Select Countries").fill("India")
    # Verify that the text input used to show and hide an example is visible.
    expect(page.get_by_placeholder("Hide/Show Example")).to_be_visible()
    # Locate the Hide button by role and accessible name, then click it.
    page.get_by_role("button", name="Hide").click()
    # Verify that the example text input becomes hidden after the click.
    expect(page.get_by_placeholder("Hide/Show Example")).to_be_hidden()


# Define a test that verifies browser alert handling.
def test_handlingAlerts(page: Page):
    # Navigate to the page that contains the alert and confirmation examples.
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    # Register a dialog handler that automatically accepts each browser dialog.
    page.on("dialog", lambda dialog: dialog.accept())
    # Locate the Confirm button by role and accessible name, then click it.
    page.get_by_role("button", name="Confirm").click()
    # Pause briefly so the browser dialog interaction can be observed.
    time.sleep(10)


# Define a test that interacts with an element inside an embedded iframe.
def test_handlingFrames(page: Page):
    # Navigate to the page that contains the iframe.
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    # Create a frame locator for the iframe identified by its CSS ID.
    pageFrame = page.frame_locator("#courses-iframe")
    # Find the All Access plan link inside the frame and click it.
    pageFrame.get_by_role("link", name="All Access plan").click()
    # Verify that the frame body contains the expected subscription text.
    expect(pageFrame.locator("body")).to_contain_text("All Access Subscription")
    # Pause briefly so the navigation result can be observed.
    time.sleep(10)


# Define a test that finds a value in a table and validates the Rice row.
def test_handlingWebTables(page: Page):
    # Navigate to the Selenium practice page that contains the offer table.
    page.goto("https://rahulshettyacademy.com/seleniumPractise/#/offers")
    # Initialize the price-column index before locating the Price header.
    priceColValue = 0
    # Iterate through each table header column.
    for index in range(page.locator("th").count()):
        # Check whether the current header has text containing Price.
        if page.locator("th").nth(index).filter(has_text="Price").count() > 0:
            # Save the matching header's column index.
            priceColValue = index
            # Print the detected price-column index for debugging.
            print(f"price column value is {priceColValue}")
            # Stop searching after the Price header is found.
            break
    # Locate the table row whose text contains Rice.
    riceRow = page.locator("tr").filter(has_text="Rice")
    # Check that the Rice row's price cell contains 37.
    expect(riceRow.locator("td").nth(priceColValue)).to_have_text("37")
    # Print a success message after the expected price is confirmed.
    print("Successfull")


# Define a test that uses mouse hover to reveal and select a menu link.
def test_HandleMouseHover(page: Page):
    # Navigate to the page that contains the mouse-hover example.
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    # Locate the mouse-hover trigger and move the pointer over it.
    page.locator("#mousehover").hover()
    # Pause briefly to allow the hover menu to appear.
    time.sleep(4)
    # Locate the Top link in the revealed menu and click it.
    page.get_by_role("link", name="Top").click()

