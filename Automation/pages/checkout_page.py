
class CheckoutPage:

    def __init__(self, page):
        self.page = page

        self.first_name = page.locator("#first-name")
        self.last_name = page.locator("#last-name")
        self.postal_code = page.locator("#postal-code")

        self.continue_button = page.locator(
            '[data-test="continue"]'
        )

        self.finish_button = page.locator(
            '[data-test="finish"]'
        )

        self.error_message = page.locator(
            '[data-test="error"]'
        )

        self.complete_header = page.locator(
            ".complete-header"
        )

    def enter_customer_information(
        self, first_name, last_name, postal_code
    ):
        self.first_name.fill(first_name)
        self.last_name.fill(last_name)
        self.postal_code.fill(postal_code)

    def continue_checkout(self):
        self.continue_button.click()

    def finish_checkout(self):
        self.finish_button.click()
