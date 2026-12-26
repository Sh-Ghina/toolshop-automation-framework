
from core.logger import get_logger
from core.driver_factory import DriverFactory
from core.base_page import BasePage


logger = get_logger()

logger.info("Starting Logger test")

driver = DriverFactory.create_driver(headless=False)

try:
    page = BasePage(driver)

    page.open("https://practicesoftwaretesting.com")

    logger.info("Toolshop website opened successfully")

finally:
    driver.quit()
    logger.info("Browser closed")
