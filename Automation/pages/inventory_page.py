
class InventoryPage:

    def __init__(self, page):
        self.page = page
        self.cart_link = page.locator(".shopping_cart_link")
        self.inventory_container = page.locator(".inventory_list")

    def add_product(self, product_slug):
        self.page.locator(
            f'[data-test="add-to-cart-{product_slug}"]'
        ).click()

    def remove_product(self, product_slug):
        self.page.locator(
            f'[data-test="remove-{product_slug}"]'
        ).click()

    def open_cart(self):
        self.cart_link.click()

    def get_cart_count(self):
        return self.page.locator(".shopping_cart_badge")
