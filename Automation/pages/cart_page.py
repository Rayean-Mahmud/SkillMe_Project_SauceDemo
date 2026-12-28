
class CartPage:

    def __init__(self, page):
        self.page = page
        self.cart_items = page.locator(".cart_item")

        self.checkout_button = page.locator(
            '[data-test="checkout"]'
        )

        self.continue_shopping_button = page.locator(
            '[data-test="continue-shopping"]'
        )

    def get_cart_item_count(self):
        return self.cart_items.count()

    def remove_product(self, product_slug):
        self.page.locator(
            f'[data-test="remove-{product_slug}"]'
        ).click()

    def checkout(self):
        self.checkout_button.click()

    def continue_shopping(self):
        self.continue_shopping_button.click()
