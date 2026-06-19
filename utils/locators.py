# For maintainability we separate web objects by page name.
# Playwright uses plain selector strings (CSS by default, "xpath=..." for XPath).


class LoginPageLocators:
    USERNAME = "#user-name"
    PASSWORD = "#password"
    SUBMIT = "#login-button"
    ERROR_MESSAGE = '[data-test="error"]'
    LOGO = ".login_logo"


class InventoryPageLocators:
    TITLE = ".title"
    INVENTORY_LIST = ".inventory_list"
