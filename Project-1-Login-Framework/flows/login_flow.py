from pages.login_page import LoginPage

class login_flow:

    def __init__(self, page):
        self.page = page
        self.login_page = LoginPage(page)

    def login(self, username: str, password: str):
        self.login_page.navigate_to_login_page()
        self.login_page.login(username, password)