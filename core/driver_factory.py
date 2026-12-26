
from selenium import webdriver
from config.browser_config import get_chrome_options


class DriverFactory:
    """
    Responsible for creating Chrome WebDriver instances.
    """

    @staticmethod
    def create_driver(headless=False):

        options = get_chrome_options(headless)

        driver = webdriver.Chrome(options=options)

        driver.implicitly_wait(0)

        return driver
