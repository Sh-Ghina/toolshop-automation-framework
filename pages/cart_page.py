from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from core.base_page import BasePage


class CartPage(BasePage):
    NAV_CART = (By.CSS_SELECTOR, "[data-test='nav-cart']")
    CART_ITEMS = (By.CSS_SELECTOR, "app-cart tbody tr")
    QUANTITY_INPUTS = (By.CSS_SELECTOR, "[data-test='product-quantity']")
    LINE_PRICES = (By.CSS_SELECTOR, "[data-test='line-price']")
    CART_TOTAL = (By.CSS_SELECTOR, "[data-test='cart-total']")
    PROCEED_BUTTON = (By.CSS_SELECTOR, "[data-test='proceed-1']")
    REMOVE_BUTTONS = (By.CSS_SELECTOR, "app-cart tbody tr .btn-danger")

    def open_cart(self):
        self.click(self.NAV_CART)
        self.wait.until(lambda driver: driver.current_url.endswith("/checkout"))
        self.wait.until(lambda driver: driver.find_elements(*self.CART_ITEMS))

    def get_items_count(self):
        return len(self.find_elements(self.CART_ITEMS))

    def get_total(self):
        return self.get_text(self.CART_TOTAL).strip()

    def get_quantities(self):
        return [
            int(item.get_attribute("value"))
            for item in self.find_elements(self.QUANTITY_INPUTS)
        ]

    def change_first_quantity(self, quantity):
        field = self.wait_for_clickable(self.QUANTITY_INPUTS)
        field.click()
        field.send_keys(Keys.CONTROL, "a")
        field.send_keys(Keys.BACKSPACE)

        self.wait.until(
            lambda driver: driver.find_element(*self.QUANTITY_INPUTS)
            .get_attribute("value") == ""
        )

        field = self.wait_for_clickable(self.QUANTITY_INPUTS)
        field.send_keys(str(quantity))
        field.send_keys(Keys.TAB)

        self.wait.until(
            lambda driver: driver.find_element(*self.QUANTITY_INPUTS)
            .get_attribute("value") == str(quantity)
        )

    def proceed_to_checkout(self):
        self.click(self.PROCEED_BUTTON)
