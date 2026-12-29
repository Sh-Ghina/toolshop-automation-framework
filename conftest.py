
import json
from pathlib import Path

import pytest

from core.driver_factory import DriverFactory
from pages.login_page import LoginPage
from pages.home_page import HomePage
from pages.product_details_page import ProductDetailsPage
from pages.cart_page import CartPage

BASE_URL = "https://practicesoftwaretesting.com"

def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default="chrome",
        choices=["chrome", "firefox"],
        help="Browser to run tests: chrome or firefox",
    )

    parser.addoption(
        "--headless",
        action="store_true",
        default=False,
        help="Run browser in headless mode",
    )


def pytest_configure(config):
    from pathlib import Path

    Path("reports").mkdir(exist_ok=True)
    Path("logs").mkdir(exist_ok=True)

TEST_FILE_ORDER = {
    "test_first_run.py": 0,
    "test_login.py": 1,
    "test_product.py": 2,
    "test_product_details.py": 3,
    "test_cart.py": 4,
    "test_checkout.py": 5,
}


def pytest_collection_modifyitems(items):
    """Keep the browser suite in its intended end-to-end sequence."""
    items[:] = [
        item
        for _, item in sorted(
            enumerate(items),
            key=lambda indexed_item: (
                TEST_FILE_ORDER.get(indexed_item[1].path.name, len(TEST_FILE_ORDER)),
                indexed_item[0],
            ),
        )
    ]


@pytest.fixture(scope="session")
def test_data():
    data_file = Path(__file__).parent / "data" / "test_data.json"

    with open(data_file, encoding="utf-8") as file:
        return json.load(file)


@pytest.fixture
def driver(request):
    browser_name = request.config.getoption("--browser")
    headless = request.config.getoption("--headless")

    browser = DriverFactory.create_driver(
        browser=browser_name,
        headless=headless,
    )

    yield browser

    browser.quit()


@pytest.fixture
def login_page(driver):
    page = LoginPage(driver)
    page.open(f"{BASE_URL}/auth/login")
    page.wait_for_visibility(page.EMAIL_INPUT)

    return page


@pytest.fixture
def logged_in_user(login_page, test_data):
    user = test_data["valid_user"]

    login_page.login(user["email"], user["password"])

    assert "login" not in login_page.driver.current_url.lower()
    assert not login_page.is_error_message_visible()

    return login_page


@pytest.fixture
def home_page(driver):
    page = HomePage(driver)
    page.open_home()
    return page

@pytest.fixture
def product_details_page(driver, home_page):
    home_page.open_first_product()

    return ProductDetailsPage(driver)

@pytest.fixture
def cart_page(product_details_page):
    product_details_page.add_to_cart()

    page = CartPage(product_details_page.driver)
    page.open_cart()

    return page
