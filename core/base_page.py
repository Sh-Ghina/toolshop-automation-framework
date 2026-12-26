
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException


class BasePage:
    """
    Base class for all application pages.
    Contains reusable browser interaction methods.
    """

    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self, url):
        """Navigate to a specific URL."""
        self.driver.get(url)

    def wait_for_visibility(self, locator):
        """Wait until an element becomes visible."""
        return self.wait.until(
            EC.visibility_of_element_located(locator)
        )

    def wait_for_clickable(self, locator):
        """Wait until an element becomes clickable."""
        return self.wait.until(
            EC.element_to_be_clickable(locator)
        )

    def click(self, locator):
        """Wait for an element and click it."""
        element = self.wait_for_clickable(locator)
        element.click()

    def type(self, locator, text, clear=True):
        """Type text into an input field."""
        element = self.wait_for_visibility(locator)

        if clear:
            element.clear()

        element.send_keys(text)

    def get_text(self, locator):
        """Get the visible text of an element."""
        element = self.wait_for_visibility(locator)
        return element.text

    def get_attribute(self, locator, attribute):
        """Get an element attribute."""
        element = self.wait_for_visibility(locator)
        return element.get_attribute(attribute)

    def is_visible(self, locator):
        """Check whether an element is visible."""
        try:
            self.wait_for_visibility(locator)
            return True

        except TimeoutException:
            return False

    def find_elements(self, locator):
        """Return all matching elements after waiting."""
        return self.wait.until(
            EC.presence_of_all_elements_located(locator)
        )
