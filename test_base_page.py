from selenium.webdriver.common.by import By

from core.driver_factory import DriverFactory
from core.base_page import BasePage


driver = DriverFactory.create_driver(headless=False)

try:
    page = BasePage(driver)

    page.open("https://practicesoftwaretesting.com")

    body = page.wait_for_visibility((By.TAG_NAME, "body"))

    print("Page Title:", driver.title)
    print("Current URL:", driver.current_url)
    print("Body visible:", body.is_displayed())

finally:
    driver.quit()