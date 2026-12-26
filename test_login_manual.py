
from selenium import webdriver

from config.browser_config import get_chrome_options
from pages.login_page import LoginPage


def main():
    options = get_chrome_options(headless=False)
    driver = webdriver.Chrome(options=options)

    try:
        login_page = LoginPage(driver)

        login_page.open(
            "https://practicesoftwaretesting.com/auth/login"
        )

        login_page.login(
            "customer4@practicesoftwaretesting.com",
            "welcome01"
        )

        print("Error visible:", login_page.is_error_message_visible())
        print("Error message:", login_page.get_error_message())

        input("Press Enter to close the browser...")

    finally:
        driver.quit()


if __name__ == "__main__":
    main()
