from playwright.sync_api import Page, expect
from flows.login_flow import login_flow
from flows.shopping_flow import shopping_flow

def test_shop_add_backpack(page: Page):
    login = login_flow(page)
    login.login("standard_user", "secret_sauce")    
    shop = shopping_flow(page)
    shop.add_product_to_cart("sauce-labs-backpack")
    shop.go_to_cart_page()
    cart_item_count = shop.get_count_of_items_in_cart()
    assert cart_item_count == 1, f"Expected 1 item in the cart," f" but found {cart_item_count}"  

def test_shop_remove_backpack(page: Page):
    login = login_flow(page)
    login.login("standard_user", "secret_sauce")
    shop = shopping_flow(page)
    shop.add_product_to_cart("sauce-labs-backpack")
    shop.go_to_cart_page()
    shop.remove_product_from_cart("sauce-labs-backpack")
    cart_item_count = shop.get_count_of_items_in_cart()
    print(f"Cart item count after removing backpack: {cart_item_count}")
    assert cart_item_count == 0, f"Expected 0 items in the cart," f" but found {cart_item_count}"
    