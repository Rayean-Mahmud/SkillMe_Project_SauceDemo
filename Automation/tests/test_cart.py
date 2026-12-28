
from playwright.sync_api import Page, expect

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage


class TestCart:

    def test_add_product_to_cart(self, page: Page):

        # Login
        login_page = LoginPage(page)
        login_page.open()
        login_page.login("standard_user", "secret_sauce")

        # Add product
        inventory_page = InventoryPage(page)
        inventory_page.add_product("sauce-labs-backpack")

        # Verify cart badge
        expect(
            inventory_page.get_cart_count()
        ).to_have_text("1")

        # Open cart
        inventory_page.open_cart()

        # Verify product is in cart
        cart_page = CartPage(page)

        expect(cart_page.cart_items).to_have_count(1)

        expect(
            cart_page.cart_items
        ).to_contain_text("Sauce Labs Backpack")

    def test_remove_product_from_cart(self, page: Page):

        # Login
        login_page = LoginPage(page)
        login_page.open()
        login_page.login("standard_user", "secret_sauce")

        # Add product
        inventory_page = InventoryPage(page)
        inventory_page.add_product("sauce-labs-backpack")

        # Open cart
        inventory_page.open_cart()

        # Remove product
        cart_page = CartPage(page)
        cart_page.remove_product("sauce-labs-backpack")

        # Verify cart is empty
        expect(cart_page.cart_items).to_have_count(0)

        # Verify cart badge is removed
        expect(
            page.locator(".shopping_cart_badge")
        ).to_have_count(0)
