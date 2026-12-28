
from playwright.sync_api import Page, expect
from pages.login_page import LoginPage


class TestLogin:

    # Test Case 1: Successful login with valid credentials
    def test_valid_login(self, page: Page):
        login_page = LoginPage(page)

        login_page.open()
        login_page.login("standard_user", "secret_sauce")

        # Verify successful login
        expect(page).to_have_url(
            "https://www.saucedemo.com/inventory.html"
        )

        expect(
            page.locator(".inventory_list")
        ).to_be_visible()

    # Test Case 2: Login with invalid credentials
    def test_invalid_login(self, page: Page):
        login_page = LoginPage(page)

        login_page.open()
        login_page.login("invalid_user", "wrong_password")

        # Verify error message
        expect(login_page.error_message).to_be_visible()

        expect(
            login_page.error_message
        ).to_contain_text(
            "Username and password do not match"
        )

    # Test Case 3: Login with empty username
    def test_empty_username(self, page: Page):
        login_page = LoginPage(page)

        login_page.open()
        login_page.login("", "secret_sauce")

        # Verify username validation message
        expect(login_page.error_message).to_be_visible()

        expect(
            login_page.error_message
        ).to_contain_text("Username is required")

    # Test Case 4: Login with empty password
    def test_empty_password(self, page: Page):
        login_page = LoginPage(page)

        login_page.open()
        login_page.login("standard_user", "")

        # Verify password validation message
        expect(login_page.error_message).to_be_visible()

        expect(
            login_page.error_message
        ).to_contain_text("Password is required")
