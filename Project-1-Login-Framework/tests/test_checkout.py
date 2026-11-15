from playwright.sync_api import Page, expect
from pages.inventory_page import InventoryPage

def test_add_backpack_to_cart(page: Page):
    inventory_page = InventoryPage(page)
    inventory_page.login("standard_user", "secret_sauce")
    inventory_page.add_backpack_to_cart()
    inventory_page.open_cart()
    number_cart = inventory_page.get_cart_item_count()
    assert number_cart == 1, f"Expected 1 item in the cart, but found {number_cart}"