from playwright.sync_api import expect
import time


class orderPage:
    def __init__(self, page) -> None:
        self.page = page

    def verifyOrderDetails(self, orderId):
        rowheader = self.page.locator("tr").filter(has_text=orderId)
        rowheader.get_by_role("button", name="View").click()
        time.sleep(2)
        expect(self.page.locator(".tagline")).to_contain_text(
            "Thank you for Shopping With Us"
        )

    def orderAvailablityOnOrdersPage(self):
        orderText = self.page.locator("div.mt-4")
        print(orderText.text_content())
        expect(orderText).to_have_text(
            "You have No Orders to show at this time. Please Visit Back Us"
        )
