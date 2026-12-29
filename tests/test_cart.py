import pytest


@pytest.mark.regression
@pytest.mark.p1
@pytest.mark.smoke
def test_product_is_added_to_cart(cart_page):
    assert cart_page.get_items_count() > 0


@pytest.mark.regression
@pytest.mark.p1
def test_cart_total_is_displayed(cart_page):
    total = cart_page.get_total()
    assert total != ""
    assert any(char.isdigit() for char in total)


@pytest.mark.regression
@pytest.mark.p2
def test_cart_quantity_can_be_changed(cart_page):
    cart_page.change_first_quantity(2)
    quantities = cart_page.get_quantities()

    assert quantities[0] == 2
