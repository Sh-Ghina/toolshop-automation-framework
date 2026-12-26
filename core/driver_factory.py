
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


class DriverFactory:

    @staticmethod
    def create_driver(headless=False):

        options = Options()

        if headless:
            options.add_argument("--headless=new")
        else:
            options.add_argument("--start-maximized")

        driver = webdriver.Chrome(options=options)

        driver.implicitly_wait(0)

        return driver
