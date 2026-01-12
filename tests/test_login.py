import pytest
import allure
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

@allure.feature("Login")
class TestLogin:

    @allure.story("Successful Login")
    def test_valid_login(self, page):
        login_page = LoginPage(page)
        inventory_page = InventoryPage(page)

        login_page.open_login_page()
        login_page.login("standard_user", "secret_sauce")

        assert inventory_page.is_opened(), "Inventory page is not opened"

    @allure.story("Login with invalid password")
    def test_invalid_password(self, page):
        login_page = LoginPage(page)

        login_page.open_login_page()
        login_page.login("standard_user", "wrong_password")

        error_message = login_page.get_error_message()
        assert "Epic sadface: Username and password do not match any user in this service" in error_message

    @allure.story("Login with locked out user")
    def test_locked_out_user(self, page):
        login_page = LoginPage(page)

        login_page.open_login_page()
        login_page.login("locked_out_user", "secret_sauce")

        error_message = login_page.get_error_message()
        assert "Epic sadface: Sorry, this user has been locked out." in error_message

    @allure.story("Login with empty fields")
    def test_empty_fields(self, page):
        login_page = LoginPage(page)

        login_page.open_login_page()
        login_page.login("", "")

        error_message = login_page.get_error_message()
        assert "Epic sadface: Username is required" in error_message

    @allure.story("Login with performance glitch user")
    def test_performance_glitch_user(self, page):
        login_page = LoginPage(page)
        inventory_page = InventoryPage(page)

        login_page.open_login_page()
        login_page.login("performance_glitch_user", "secret_sauce")

        assert inventory_page.is_opened(), "Inventory page is not opened after delay"
