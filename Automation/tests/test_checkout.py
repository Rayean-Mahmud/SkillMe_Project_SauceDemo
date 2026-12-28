
from playwright.sync_api import Page, expect

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


class TestCheckout:

    def test_successful_checkout(self, page: Page):

        # Login
        login_page = LoginPage(page)
        login_page.open()
        login_page.login("standard_user", "secret_sauce")

        # Add product
        inventory_page = InventoryPage(page)
        inventory_page.add_product("sauce-labs-backpack")
        inventory_page.open_cart()

        # Proceed to checkout
        cart_page = CartPage(page)
        cart_page.checkout()

        # Enter customer information
        checkout_page = CheckoutPage(page)

        checkout_page.enter_customer_information(
            "Rayean",
            "Mahmud",
            "4000"
        )

        checkout_page.continue_checkout()

        # Verify checkout overview
        expect(page).to_have_url(
            "https://www.saucedemo.com/checkout-step-two.html"
        )

        expect(
            page.locator(".cart_item")
        ).to_have_count(1)

        # Complete order
        checkout_page.finish_checkout()

        # Verify successful checkout
        expect(page).to_have_url(
            "https://www.saucedemo.com/checkout-complete.html"
        )

        expect(
            checkout_page.complete_header
        ).to_have_text("Thank you for your order!")

    def test_checkout_with_missing_information(self, page: Page):

        # Login
        login_page = LoginPage(page)
        login_page.open()
        login_page.login("standard_user", "secret_sauce")

        # Add product and open cart
        inventory_page = InventoryPage(page)
        inventory_page.add_product("sauce-labs-backpack")
        inventory_page.open_cart()

        # Proceed to checkout
        cart_page = CartPage(page)
        cart_page.checkout()

        # Continue without entering required information
        checkout_page = CheckoutPage(page)
        checkout_page.continue_checkout()

        # Verify validation error
        expect(
            checkout_page.error_message
        ).to_be_visible()

        expect(
            checkout_page.error_message
        ).to_contain_text("First Name is required")
