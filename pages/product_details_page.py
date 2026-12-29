from selenium.webdriver.common.by import By
from core.base_page import BasePage


class ProductDetailsPage(BasePage):

    PRODUCT_NAME = (By.CSS_SELECTOR, "[data-test='product-name']")
    PRODUCT_PRICE = (By.CSS_SELECTOR, "[data-test='unit-price']")
    PRODUCT_DESCRIPTION = (By.CSS_SELECTOR, "[data-test='product-description']")
    PRODUCT_IMAGE = (By.CSS_SELECTOR, "[data-test='product-image']")
    ADD_TO_CART_BUTTON = (By.CSS_SELECTOR, "[data-test='add-to-cart']")
    CART_QUANTITY = (By.CSS_SELECTOR, "[data-test='cart-quantity']")

    def is_product_name_displayed(self):
        return self.is_visible(self.PRODUCT_NAME)

    def get_product_name(self):
        return self.get_text(self.PRODUCT_NAME).strip()

    def get_product_price(self):
        return self.get_text(self.PRODUCT_PRICE).strip()

    def get_product_description(self):
        return self.get_text(self.PRODUCT_DESCRIPTION).strip()

    def is_product_image_displayed(self):
        return self.is_visible(self.PRODUCT_IMAGE)

    def is_add_to_cart_button_displayed(self):
        return self.is_visible(self.ADD_TO_CART_BUTTON)
    
    def add_to_cart(self):
        previous_quantity = self._get_cart_quantity()
        self.click(self.ADD_TO_CART_BUTTON)
        self.wait.until(
            lambda driver: self._get_cart_quantity(driver) > previous_quantity
            or "Product added to shopping cart"
            in driver.find_element(By.TAG_NAME, "body").text
        )

    def _get_cart_quantity(self, driver=None):
        driver = driver or self.driver
        badges = driver.find_elements(*self.CART_QUANTITY)
        return int(badges[0].text) if badges and badges[0].text.strip() else 0
