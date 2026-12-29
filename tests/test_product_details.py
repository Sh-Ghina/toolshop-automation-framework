
import pytest


@pytest.mark.regression
@pytest.mark.p1
@pytest.mark.smoke
def test_product_details_are_displayed(product_details_page):
    assert product_details_page.is_product_name_displayed()

    assert product_details_page.get_product_name() != ""

    assert product_details_page.get_product_price() != ""


@pytest.mark.regression
@pytest.mark.p2
def test_product_description_is_displayed(product_details_page):
    description = product_details_page.get_product_description()

    assert description != ""


@pytest.mark.regression
@pytest.mark.p2
def test_add_to_cart_button_is_displayed(product_details_page):
    assert product_details_page.is_add_to_cart_button_displayed()
