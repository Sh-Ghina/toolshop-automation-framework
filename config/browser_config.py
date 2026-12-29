
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions


def get_chrome_options(headless=False):
    """Configure Chrome browser options."""

    options = ChromeOptions()

    if headless:
        options.add_argument("--headless=new")
        options.add_argument("--window-size=1920,1080")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
    else:
        options.add_argument("--start-maximized")

    options.add_argument("--disable-notifications")

    return options


def get_firefox_options(headless=False):
    """Configure Firefox browser options."""

    options = FirefoxOptions()

    if headless:
        options.add_argument("-headless")

    return options
