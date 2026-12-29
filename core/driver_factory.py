
from selenium import webdriver

from config.browser_config import (
    get_chrome_options,
    get_firefox_options,
)


class DriverFactory:
    """
    Responsible for creating WebDriver instances.
    """

    @staticmethod
    def create_driver(browser="chrome", headless=False):

        browser = browser.lower()

        if browser == "chrome":
            options = get_chrome_options(headless)
            driver = webdriver.Chrome(options=options)

        elif browser == "firefox":
            options = get_firefox_options(headless)
            driver = webdriver.Firefox(options=options)

        else:
            raise ValueError(
                f"Unsupported browser: {browser}. "
                "Choose chrome or firefox."
            )

        driver.implicitly_wait(0)

        return driver
