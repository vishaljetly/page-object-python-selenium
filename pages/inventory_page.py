from pages.base_page import BasePage
from utils.locators import InventoryPageLocators


# Landing page shown after a successful login on saucedemo.com.
class InventoryPage(BasePage):
    def __init__(self, page):
        self.locator = InventoryPageLocators
        super().__init__(page)

    def get_title_text(self):
        return self.page.locator(self.locator.TITLE).inner_text()

    def is_loaded(self):
        return self.page.locator(self.locator.INVENTORY_LIST).is_visible()
