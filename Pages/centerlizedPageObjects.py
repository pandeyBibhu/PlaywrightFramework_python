from Pages.LoginPage import loginPage
from Pages.DashboardPage import dashboard
from Pages.OrderPage import orderPage


class pageObjects:
    def __init__(self, page) -> None:
        self.login = loginPage(page)
        self.dashboard = dashboard(page)
        self.order = orderPage(page)
