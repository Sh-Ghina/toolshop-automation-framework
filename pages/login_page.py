
from selenium.webdriver.common.by import By

from core.base_page import BasePage


class LoginPage(BasePage):

    # Locators
    EMAIL_INPUT = (By.CSS_SELECTOR, "[data-test='email']")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "[data-test='password']")
    LOGIN_FORM = (By.CSS_SELECTOR, "[data-test='login-form']")
    LOGIN_BUTTON = (By.CSS_SELECTOR, "[data-test='login-submit']")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='login-error']")

    # Actions
    def enter_email(self, email):
        self.type(self.EMAIL_INPUT, email)

    def enter_password(self, password):
        self.type(self.PASSWORD_INPUT, password)

    def click_login(self):
        self.click(self.LOGIN_BUTTON)

    def login(self, email, password):
        self.enter_email(email)
        self.enter_password(password)
        self.click_login()

    # Validations
    def get_error_message(self):
        return self.get_text(self.ERROR_MESSAGE)

    def is_error_message_visible(self):
        return self.is_visible(self.ERROR_MESSAGE)
