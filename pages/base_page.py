from playwright.sync_api import Page


# This Base class provides shared helpers for every page that inherits from it.
# Playwright locators auto-wait for actionability, so explicit waits are unnecessary.
class BasePage:
    def __init__(self, page: Page, base_url="https://www.saucedemo.com/"):
        self.base_url = base_url
        self.page = page

    def find(self, selector):
        return self.page.locator(selector)

    def open(self, path=""):
        self.page.goto(self.base_url + path)

    def get_title(self):
        return self.page.title()

    def get_url(self):
        return self.page.url

    def hover(self, selector):
        self.page.locator(selector).hover()
