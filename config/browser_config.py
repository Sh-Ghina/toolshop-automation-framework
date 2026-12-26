
from selenium.webdriver.chrome.options import Options


def get_chrome_options(headless=False):
    """
    Configure Chrome browser options.
    """

    options = Options()

    if headless:
        options.add_argument("--headless=new")
        options.add_argument("--window-size=1920,1080")
    else:
        options.add_argument("--start-maximized")

    options.add_argument("--disable-notifications")

    return options
