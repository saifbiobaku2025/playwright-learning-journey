from playwright.sync_api import Page, expect
from pages.base_page import BasePage
from pages.inventory_page import InventoryPage

class CartPage(BasePage):

    def __init__(self, page):
        super().__init__(page)
        self.product = page.locator(".inventory_item_name")
        self.checkout_button = page.locator("#checkout")
        self.continue_shopping_button = page.locator("[data-test=\"continue-shopping\"]")
        self.cart_badge = page.locator("[data-test=\"shopping-cart-link\"]")

    def get_cart_item_count(self) -> int:
        # Check if the badge element exists and has text content
        if not self.cart_badge.is_visible():
            return 0
        text = self.cart_badge.text_content().strip()
        return int(text) if text.isdigit() else 0

    def open_cart(self):
        self.click(self.cart_badge)

    def remove_product(self,product_id: str) -> None:
        remove_button = self.page.locator(f"#remove-{product_id}")
        self.expect_visible_now(remove_button)
        self.click(remove_button)

    def has_product(self, name: str) -> bool:
        pass

    def checkout(self) -> None:
        self.click(self.checkout_button)

    def continue_shopping(self) -> None:
        pass

