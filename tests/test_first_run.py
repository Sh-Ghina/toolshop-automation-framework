import pytest

@pytest.mark.smoke
@pytest.mark.p1
def test_open_toolshop(driver):
    driver.get("https://practicesoftwaretesting.com")
    assert "practicesoftwaretesting.com" in driver.current_url
