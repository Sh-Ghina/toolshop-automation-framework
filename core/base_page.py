
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.common.exceptions import StaleElementReferenceException
from core.logger import get_logger

class BasePage:
    """
    Base class for all application pages.
    Contains reusable browser interaction methods.
    """

    def __init__(self, driver, timeout=30):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)
        self.logger = get_logger()

    def open(self, url):
        """Navigate to a specific URL."""
        self.logger.info(f"Opening URL: {url}")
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
    
    def _retry_on_stale(self, locator, condition, action, retries=3):
            """
        Retry an action if the element becomes stale.
        Re-finds the element before each retry.
        """
            for attempt in range(retries):
                try:
                    element = self.wait.until(condition(locator))
                    return action(element)
    
                except StaleElementReferenceException:
                    if attempt == retries - 1:
                        raise

    def click(self, locator):
        """Wait for an element and click it with retry."""

        self.logger.info(f"Clicking element: {locator}")

        return self._retry_on_stale(
            locator,
            EC.element_to_be_clickable,
            lambda element: element.click()
        )


    def type(self, locator, text, clear=True):
        """Type text into an input field with retry."""

        self.logger.info(
            f"Typing into element: {locator} "
            f"(characters: {len(text)})"
        )

        def enter_text(element):
            if clear:
                element.clear()

            element.send_keys(text)

        return self._retry_on_stale(
            locator,
            EC.visibility_of_element_located,
            enter_text
        )


    def get_text(self, locator):
        """Get element text with retry."""
        return self._retry_on_stale(
            locator,
            EC.visibility_of_element_located,
            lambda element: element.text
        )


    def get_attribute(self, locator, attribute):
        """Get element attribute with retry."""
        return self._retry_on_stale(
            locator,
            EC.visibility_of_element_located,
            lambda element: element.get_attribute(attribute)
        )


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
        
    
