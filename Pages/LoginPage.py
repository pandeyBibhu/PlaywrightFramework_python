class loginPage:
    def __init__(self, page) -> None:
        self.page = page

    def navigate(self, username, password):
        self.page.goto("https://rahulshettyacademy.com/client")
        self.page.get_by_placeholder("email@example.com").fill(username)
        self.page.get_by_placeholder("enter your passsword").fill(password)
        self.page.locator("#login").click()
