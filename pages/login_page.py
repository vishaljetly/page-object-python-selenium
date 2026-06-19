from pages.base_page import BasePage
from pages.inventory_page import InventoryPage
from utils import users
from utils.locators import LoginPageLocators


class LoginPage(BasePage):
    def __init__(self, page):
        self.locator = LoginPageLocators
        super().__init__(page)

    def is_loaded(self):
        return self.page.locator(self.locator.SUBMIT).is_visible()

    def enter_username(self, username):
        self.page.locator(self.locator.USERNAME).fill(username)

    def enter_password(self, password):
        self.page.locator(self.locator.PASSWORD).fill(password)

    def click_login_button(self):
        self.page.locator(self.locator.SUBMIT).click()

    def login(self, user):
        user = users.get_user(user)
        if not user:
            return
        self.enter_username(user["username"])
        self.enter_password(user["password"])
        self.click_login_button()

    def login_with_valid_user(self, user):
        self.login(user)
        return InventoryPage(self.page)

    def login_with_in_valid_user(self, user):
        self.login(user)
        return self.page.locator(self.locator.ERROR_MESSAGE).inner_text()
