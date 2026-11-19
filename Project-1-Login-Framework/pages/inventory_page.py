from playwright.sync_api import Page 
from pages.base_page import BasePage

class InventoryPage(BasePage):

    def __init__(self, page: Page):
        super().__init__(page)
        self.open_menu_button = page.locator("#react-burger-menu-btn")
        self.logout_sidebar_link = page.locator("[data-test=\"logout-sidebar-link\"]")

    def add_product_to_cart(self, product_id: str):
        product_button = self.page.locator(f"#add-to-cart-{product_id}")
        self.expect_visible_now(product_button)
        self.click(product_button)

    def logout(self):
        self.expect_visible_now(self.open_menu_button)
        self.click(self.open_menu_button)
        self.expect_visible_now(self.logout_sidebar_link)
        self.click(self.logout_sidebar_link)

    