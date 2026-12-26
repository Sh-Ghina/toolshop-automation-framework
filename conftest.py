
import json
from pathlib import Path

import pytest

from core.driver_factory import DriverFactory
from pages.login_page import LoginPage
from pages.home_page import HomePage
from pages.product_details_page import ProductDetailsPage

BASE_URL = "https://practicesoftwaretesting.com"


@pytest.fixture(scope="session")
def test_data():
    data_file = Path(__file__).parent / "data" / "test_data.json"

    with open(data_file, encoding="utf-8") as file:
        return json.load(file)


@pytest.fixture
def driver():
    browser = DriverFactory.create_driver(headless=False)

    yield browser

    browser.quit()


@pytest.fixture
def login_page(driver):
    page = LoginPage(driver)
    page.open(f"{BASE_URL}/auth/login")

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