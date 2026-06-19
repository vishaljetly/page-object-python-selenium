import re

from playwright.sync_api import expect

from pages.inventory_page import InventoryPage
from utils.locators import InventoryPageLocators, LoginPageLocators
from utils.test_cases import case_description


# Login page tests for saucedemo.com, migrated from Selenium/unittest to Playwright/pytest.
# Playwright's web-first assertions (expect) auto-wait, so no explicit waits are needed.

class TestLoginPage:

    def test_page_load(self, login_page):
        print("\n" + str(case_description(0)))
        expect(login_page.page.locator(LoginPageLocators.SUBMIT)).to_be_visible()

    def test_login_with_valid_user(self, login_page):
        print("\n" + str(case_description(1)))
        inventory = login_page.login_with_valid_user("valid_user")
        expect(login_page.page).to_have_url(re.compile("inventory.html"))
        expect(login_page.page.locator(InventoryPageLocators.TITLE)).to_have_text("Products")
        assert isinstance(inventory, InventoryPage)

    def test_login_with_invalid_user(self, login_page):
        print("\n" + str(case_description(2)))
        error = login_page.login_with_in_valid_user("invalid_user")
        assert "do not match any user" in error

    def test_login_with_locked_out_user(self, login_page):
        print("\n" + str(case_description(3)))
        error = login_page.login_with_in_valid_user("locked_out_user")
        assert "locked out" in error
