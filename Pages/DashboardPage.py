from playwright.sync_api import expect


class dashboard:
    def __init__(self, page) -> None:
        self.page = page

    def Verifydashboard(self):
        expect(self.page.get_by_role("heading", name="Automation")).to_have_text(
            "Automation"
        )
        self.page.get_by_role("button", name="ORDERS").click()
