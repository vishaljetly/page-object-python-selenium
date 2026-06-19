
# Playwright Page Object Model with Python

Page-object-model (POM) is a pattern you can apply to build a maintainable UI automation framework. Every page inherits from a base class that provides shared functionality, so common behavior lives in one place and locators stay decoupled from test logic.

## Overview

This project demonstrates a minimal Page Object Model (POM) test framework using **Playwright for Python** and **pytest**. The login flow was migrated from Selenium/`unittest` to Playwright and repointed at the stable [saucedemo.com](https://www.saucedemo.com/) demo site.

Playwright bundles its own browser binaries (no ChromeDriver/`webdriver-manager` version drift) and auto-waits for elements to be actionable, which removes the explicit-wait boilerplate the Selenium version needed.

## Base Page

`BasePage` provides shared helpers around a Playwright `Page`:
```python
# base_page.py
class BasePage:
    def __init__(self, page, base_url="https://www.saucedemo.com/"):
        self.base_url = base_url
        self.page = page

    def find(self, selector):
        return self.page.locator(selector)  # auto-waits on use
```

## Login Page

`LoginPage` is derived from `BasePage` and models the saucedemo login form:
```python
# login_page.py
class LoginPage(BasePage):
    def login_with_valid_user(self, user):
        self.login(user)
        return InventoryPage(self.page)
```

## Tests

Tests use pytest with the `login_page` fixture (defined in `conftest.py`) and Playwright's web-first `expect()` assertions:
```python
# test_login_page.py
def test_login_with_valid_user(self, login_page):
    login_page.login_with_valid_user("valid_user")
    expect(login_page.page).to_have_url(re.compile("inventory.html"))
```

## Project Structure

```
pages/          # Page Objects (BasePage, LoginPage, InventoryPage)
tests/          # pytest test modules
utils/          # Locators, users (test data), test case descriptions
conftest.py     # Playwright fixtures
pytest.ini      # pytest + base URL config
requirements.txt
```

## Setup (Virtual Environment)

```bash
python3 -m venv .venv
source .venv/bin/activate          # macOS / Linux
# On Windows: .venv\\Scripts\\activate
pip install --upgrade pip
pip install -r requirements.txt
playwright install chromium        # one-time browser download
```

Deactivate with:

```bash
deactivate
```

## Browser Management

Playwright downloads and manages its own browser binaries, so there is no ChromeDriver to keep in sync. Install (or update) them with:

```bash
playwright install chromium        # or: playwright install --with-deps chromium  (CI)
```

## Running Tests

Run all tests (headless by default):
```bash
pytest
```

Run with a visible browser:
```bash
pytest --headed
```

Run a single test:
```bash
pytest tests/test_login_page.py::TestLoginPage::test_login_with_valid_user
```

Generate a self-contained HTML report:
```bash
python run_tests.py
# or: pytest --html=reports/report.html --self-contained-html
```
The report is written to `reports/` (timestamped).

## Cross-browser

Playwright ships Chromium, Firefox, and WebKit. Install them and select at runtime:
```bash
playwright install firefox webkit
pytest --browser chromium --browser firefox --browser webkit
```

## Test Data

saucedemo credentials live in `utils/users.py`. All accounts use the password `secret_sauce`; the suite exercises `standard_user` (valid), `locked_out_user`, and a non-existent user (invalid).

## License

See `LICENSE`.
