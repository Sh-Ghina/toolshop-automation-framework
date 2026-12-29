from selenium.webdriver.common.by import By
from core.base_page import BasePage


class CheckoutPage(BasePage):
    NEXT_BUTTON = (By.CSS_SELECTOR, "[data-test='proceed-2']")
    CONFIRM_BUTTON = (By.CSS_SELECTOR, "[data-test='finish']")
    SUCCESS_MESSAGE = (By.CSS_SELECTOR, "[data-test='payment-success-message']")
    SIGN_IN_BUTTON = (By.CSS_SELECTOR, "[data-test='login-submit']")

    FIRST_NAME = (By.CSS_SELECTOR, "[data-test='first-name']")
    LAST_NAME = (By.CSS_SELECTOR, "[data-test='last-name']")
    ADDRESS = (By.CSS_SELECTOR, "[data-test='street']")
    POSTCODE = (By.CSS_SELECTOR, "[data-test='postal_code']")
    CITY = (By.CSS_SELECTOR, "[data-test='city']")
    STATE = (By.CSS_SELECTOR, "[data-test='state']")
    COUNTRY = (By.CSS_SELECTOR, "[data-test='country']")
    PHONE = (By.CSS_SELECTOR, "[data-test='phone']")

    def fill_billing_address(self, address):
        fields = {
            self.FIRST_NAME: address["first_name"],
            self.LAST_NAME: address["last_name"],
            self.ADDRESS: address["street"],
            self.POSTCODE: address["postal_code"],
            self.CITY: address["city"],
            self.STATE: address["state"],
            self.COUNTRY: address["country"],
            self.PHONE: address["phone"],
        }

        for locator, value in fields.items():
            self.type(locator, value)

    def continue_checkout(self):
        self.click(self.NEXT_BUTTON)

    def confirm_order(self):
        self.click(self.CONFIRM_BUTTON)

    def is_order_successful(self):
        return self.is_visible(self.SUCCESS_MESSAGE)

    def is_sign_in_step_displayed(self):
        return self.is_visible(self.SIGN_IN_BUTTON)
