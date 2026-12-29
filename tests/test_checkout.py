import pytest

from pages.home_page import HomePage
from pages.product_details_page import ProductDetailsPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


@pytest.mark.regression
@pytest.mark.p1
def test_checkout_page_can_be_opened(driver):

    home = HomePage(driver)
    home.open_home()
    home.open_first_product()

    product = ProductDetailsPage(driver)
    product.add_to_cart()

    cart = CartPage(driver)
    cart.open_cart()
    cart.proceed_to_checkout()

    checkout = CheckoutPage(driver)
    assert checkout.is_sign_in_step_displayed()
