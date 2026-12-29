
import pytest


@pytest.mark.smoke
@pytest.mark.p1
def test_product_list_is_displayed(home_page):
    assert home_page.is_product_grid_displayed()

    assert home_page.get_products_count() > 0

    assert len(home_page.get_product_names()) > 0


@pytest.mark.regression
@pytest.mark.p2
def test_products_can_be_sorted_by_name(home_page):
    home_page.sort_products("Name (A - Z)")

    names = home_page.get_product_names()

    assert names == sorted(names, key=str.casefold)


@pytest.mark.regression
@pytest.mark.p2
def test_products_can_be_sorted_by_price(home_page):
    home_page.sort_products("Price (Low - High)")

    prices = home_page.get_product_prices()

    assert len(prices) > 0
    assert prices == sorted(prices)


@pytest.mark.regression
@pytest.mark.smoke
@pytest.mark.p1
def test_search_for_existing_product(home_page):
    keyword = "pliers"

    home_page.search_product(keyword)

    names = home_page.get_product_names()

    assert len(names) > 0

    assert all(
        keyword.lower() in name.lower()
        for name in names
    )
