
import re

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.common.exceptions import StaleElementReferenceException
from core.base_page import BasePage


class HomePage(BasePage):

    SEARCH_INPUT = (By.CSS_SELECTOR, "[data-test='search-query']")
    SEARCH_BUTTON = (By.CSS_SELECTOR, "[data-test='search-submit']")

    PRODUCT_GRID = (By.CSS_SELECTOR, ".col-md-9")
    PRODUCT_NAMES = (By.CSS_SELECTOR, "[data-test='product-name']")
    PRODUCT_PRICES = (By.CSS_SELECTOR, "[data-test='product-price']")

    SORT_DROPDOWN = (By.CSS_SELECTOR, "[data-test='sort']")

    def open_home(self):
        self.open("https://practicesoftwaretesting.com")
        self.wait.until(lambda driver: driver.find_elements(*self.PRODUCT_NAMES))

    def search_product(self, keyword):
        search_field = self.wait.until(
            lambda driver: driver.find_element(*self.SEARCH_INPUT)
        )

        search_field.clear()
        self.type(self.SEARCH_INPUT, keyword)
        self.click(self.SEARCH_BUTTON)

        self.wait.until(
            lambda driver: self._check_search_results(keyword)
        )


    def _check_search_results(self, keyword):
        try:
            names = self.get_product_names()

            return (
                len(names) > 0
                and all(keyword.lower() in name.lower() for name in names)
            )
        except StaleElementReferenceException:
            return False

    def sort_products(self, option):
        self.wait.until(
            lambda driver: self.is_visible(self.SORT_DROPDOWN)
        )

        dropdown = Select(
            self.driver.find_element(*self.SORT_DROPDOWN)
        )

        dropdown.select_by_visible_text(option)

        if option == "Name (A - Z)":
            self.wait.until(
                lambda driver: self._check_name_sort()
            )

        elif option == "Price (Low - High)":
            self.wait.until(
                lambda driver: self._check_price_sort()
            )


    def _check_name_sort(self):
        try:
            return self.is_sorted_by_name()
        except StaleElementReferenceException:
            return False


    def _check_price_sort(self):
        try:
            return self.is_sorted_by_price()
        except StaleElementReferenceException:
            return False

    def get_product_names(self):
        elements = self.find_elements(self.PRODUCT_NAMES)

        return [
            element.text.strip()
            for element in elements
            if element.text.strip()
        ]

    def get_product_prices(self):
        elements = self.find_elements(self.PRODUCT_PRICES)

        prices = []

        for element in elements:
            price_text = element.text.strip()
            price = re.sub(r"[^\d.]", "", price_text)

            if price:
                prices.append(float(price))

        return prices

    def is_sorted_by_name(self):
        names = self.get_product_names()

        return (
            len(names) > 0
            and names == sorted(names, key=str.casefold)
        )

    def is_sorted_by_price(self):
        prices = self.get_product_prices()

        return (
            len(prices) > 0
            and prices == sorted(prices)
        )

    def is_product_grid_displayed(self):
        self.wait_for_visibility(self.PRODUCT_GRID)
        return True

    def get_products_count(self):
        return len(self.get_product_names())
    
    def open_first_product(self):
        self.logger.info("Opening the first product")

        self.wait.until(
            lambda driver: driver.find_elements(*self.PRODUCT_NAMES)
        )

        self.click(self.PRODUCT_NAMES)
