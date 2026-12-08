from playwright.sync_api import Playwright, Page
from Pages.centerlizedPageObjects import pageObjects
import pytest


def pytest_addoption(parser):
    parser.addoption(
        "--browser_name",
        action="store",
        default="chrome",
        help="Browser selection: chrome, firefox, webkit",
    )
    parser.addoption(
        "--headless",
        action="store",
        default="true",
        help="Run browser in headless mode: true or false",
    )


@pytest.fixture(scope="session")
def browser(playwright: Playwright, request):
    browser_name = request.config.getoption("browser_name")
    headless = request.config.getoption("--headless").lower() == "true"
    if browser_name == "chrome":
        browser = playwright.chromium.launch(headless=False)

    elif browser_name == "firefox":
        browser = playwright.firefox.launch(headless=False)
    elif browser_name == "webkit":
        browser = playwright.webkit.launch(headless=False)
    else:
        raise ValueError(f"Unsupported browser:{browser_name}")

    yield browser

    browser.close()


# @pytest.fixture(scope="function")
# def context(browser):
#     context = browser.new_context()


#     yield context
#     context.close()
@pytest.fixture(scope="function")
def context(browser, request):
    context = browser.new_context()

    context.tracing.start(screenshots=True, snapshots=True, sources=True)

    yield context

    trace_name = f"Reports/{request.node.name}.zip"
    context.tracing.stop(path=trace_name)
    context.close()


@pytest.fixture(scope="function")
def page(context):
    page = context.new_page()
    yield page


@pytest.fixture(scope="session")
def user_Credentials(request, Indirect=True):
    return request.param


# @pytest.fixture(scope="function")
# def getPageObjects(page) -> pageObjects:
#     return pageObjects(page)
