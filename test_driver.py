
from core.driver_factory import DriverFactory

driver = DriverFactory.create_driver(headless=True)

try:
    driver.get("https://practicesoftwaretesting.com")

    print("Page Title:", driver.title)
    print("Current URL:", driver.current_url)

finally:
    driver.quit()
