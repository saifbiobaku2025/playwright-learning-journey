from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage    

class shopping_flow:

    def __init__(self, page):
        self.page = page
        self.inventory_page = InventoryPage(page)
        self.cart_page = CartPage(page)

    def add_product_to_cart(self, product_name: str):
        self.inventory_page.add_product_to_cart(product_name)

    def remove_product_from_cart(self, product_name: str):
        self.cart_page.remove_product(product_name)

    def go_to_cart_page(self):
        self.cart_page.open_cart()

    def get_count_of_items_in_cart(self) -> int:
        return self.cart_page.get_cart_item_count()


  