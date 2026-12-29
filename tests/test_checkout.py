import pytest

from pages.checkout_page import CheckoutPage


@pytest.mark.regression
@pytest.mark.p1
@pytest.mark.smoke
def test_checkout_page_can_be_opened(cart_page):
    cart_page.proceed_to_checkout()

    checkout = CheckoutPage(cart_page.driver)
    assert checkout.is_sign_in_step_displayed()
