from pages.base_page import BasePage
from playwright.sync_api import expect

class LoginPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.username_input = page.locator('[data-test="username"]')
        self.password_input = page.locator('[data-test="password"]')
        self.login_button = page.locator('[data-test="login-button"]')
        self.error_message = page.locator("h3[data-test='error']")
        self.menu_button = page.get_by_role("button", name="Open Menu")

    def navigate_to_login_page(self):
        self.page.goto(self.LOGIN_URL, wait_until=self.LOAD_STATE)  
        expect(self.username_input).to_be_visible(timeout=self.DEFAULT_TIMEOUT)


    def is_login_page_visible(self) -> bool:
        return self.username_input.is_visible() 

    def login(self, username: str, password: str) -> None:
        self.expect_visible_now(self.username_input)
        self.expect_visible_now(self.password_input)
        self.expect_visible_now(self.login_button)  
        self.fill(self.username_input, username)
        self.fill(self.password_input, password)
        self.click(self.login_button)

    def get_error_message(self):
        return self.error_message.text_content()