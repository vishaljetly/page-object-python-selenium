import pytest

from pages.login_page import LoginPage


@pytest.fixture(scope="session")
def browser_type_launch_args(browser_type_launch_args):
    """Mirror the Chrome flags the old Selenium BaseTest used."""
    return {
        **browser_type_launch_args,
        "args": ["--no-sandbox", "--disable-extensions", "--disable-gpu"],
    }


@pytest.fixture
def login_page(page, base_url):
    """Open saucedemo (its landing page is the login page) and return a LoginPage."""
    page.goto(base_url)
    return LoginPage(page)
