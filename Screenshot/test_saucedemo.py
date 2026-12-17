
import unittest
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class SauceDemoTests(unittest.TestCase):

    BASE_URL = "https://www.saucedemo.com/"
    USERNAME = "standard_user"
    PASSWORD = "secret_sauce"

    @classmethod
    def setUpClass(cls):
        options = webdriver.FirefoxOptions()
        options.add_argument("--width=1366")
        options.add_argument("--height=768")

        cls.driver = webdriver.Firefox(options=options)
        cls.wait = WebDriverWait(cls.driver, 15)

    def setUp(self):
        self.driver.get(self.BASE_URL)
        time.sleep(2)

    def tearDown(self):
        self.driver.delete_all_cookies()

    @classmethod
    def tearDownClass(cls):
        cls.driver.quit()

    def pause(self, seconds=1):
        """Pause execution so browser actions are visible."""
        time.sleep(seconds)

    def login(self):
        username = self.wait.until(
            EC.visibility_of_element_located((By.ID, "user-name"))
        )
        username.send_keys(self.USERNAME)
        self.pause()

        password = self.driver.find_element(
            By.ID, "password"
        )
        password.send_keys(self.PASSWORD)
        self.pause()

        self.driver.find_element(
            By.ID, "login-button"
        ).click()
        self.pause()

    # TC-001: Valid Login

    def test_valid_login(self):
        self.login()

        inventory = self.wait.until(
            EC.visibility_of_element_located(
                (By.CLASS_NAME, "inventory_list")
            )
        )

        self.assertTrue(inventory.is_displayed())
        self.assertIn("inventory", self.driver.current_url)

        self.pause()
        print("\nPASS: Valid login successful.")

    #  Successful Checkout

    def test_successful_checkout(self):

        # Login
        self.login()

        self.wait.until(
            EC.visibility_of_element_located(
                (By.CLASS_NAME, "inventory_list")
            )
        )
        self.pause()

        # Add product to cart
        self.wait.until(
            EC.element_to_be_clickable(
                (By.ID, "add-to-cart-sauce-labs-backpack")
            )
        ).click()
        self.pause()

        # Verify cart badge
        cart_badge = self.wait.until(
            EC.visibility_of_element_located(
                (By.CLASS_NAME, "shopping_cart_badge")
            )
        )
        self.assertEqual(cart_badge.text, "1")
        self.pause()

        # Open cart
        self.driver.find_element(
            By.CLASS_NAME, "shopping_cart_link"
        ).click()
        self.pause()

        # Verify cart item
        cart_item = self.wait.until(
            EC.visibility_of_element_located(
                (By.CLASS_NAME, "cart_item")
            )
        )
        self.assertTrue(cart_item.is_displayed())
        self.pause()

        # Click checkout
        self.driver.find_element(
            By.ID, "checkout"
        ).click()
        self.pause()

        # Enter customer information
        self.wait.until(
            EC.visibility_of_element_located(
                (By.ID, "first-name")
            )
        ).send_keys("Test")
        self.pause()

        self.driver.find_element(
            By.ID, "last-name"
        ).send_keys("User")
        self.pause()

        self.driver.find_element(
            By.ID, "postal-code"
        ).send_keys("1207")
        self.pause()

        # Continue
        self.driver.find_element(
            By.ID, "continue"
        ).click()
        self.pause()

        self.wait.until(
            EC.visibility_of_element_located(
                (By.CLASS_NAME, "checkout_summary_container")
            )
        )
        self.pause()

        # Finish checkout
        self.driver.find_element(
            By.ID, "finish"
        ).click()
        self.pause()

        # Verify order confirmation
        confirmation = self.wait.until(
            EC.visibility_of_element_located(
                (By.CLASS_NAME, "complete-header")
            )
        )

        self.assertEqual(
            confirmation.text,
            "Thank you for your order!"
        )

        self.pause()
        print("\nPASS: Checkout completed successfully.")


if __name__ == "__main__":
    unittest.main(verbosity=2)
