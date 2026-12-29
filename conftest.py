
import json
import os
from pathlib import Path
import re
from uuid import uuid4

import pytest
from pytest_html import extras

from core.logger import close_logger, get_logger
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
    project_root = Path(config.rootpath)
    (project_root / "reports" / "screenshots").mkdir(parents=True, exist_ok=True)
    (project_root / "logs").mkdir(parents=True, exist_ok=True)
    get_logger().info("pytest process initialized")


def pytest_unconfigure(config):
    close_logger()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if not report.failed or report.when not in {"setup", "call"}:
        return

    driver = item.funcargs.get("driver")
    if driver is None:
        return

    worker_id = os.environ.get("PYTEST_XDIST_WORKER", "main")
    test_name = re.sub(r"[^A-Za-z0-9_.-]+", "_", item.nodeid).strip("_")
    screenshot_dir = Path(item.config.rootpath) / "reports" / "screenshots"
    screenshot_path = screenshot_dir / f"{worker_id}-{test_name}-{uuid4().hex}.png"

    try:
        if driver.save_screenshot(str(screenshot_path)):
            report.extras = getattr(report, "extras", []) + [
                extras.image(
                    driver.get_screenshot_as_base64(),
                    name=f"Screenshot ({worker_id})",
                    mime_type="image/png",
                )
            ]
    except Exception as error:
        report.sections.append(("Screenshot capture", str(error)))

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
