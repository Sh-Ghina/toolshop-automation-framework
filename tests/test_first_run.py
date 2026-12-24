from selenium import webdriver


def test_open_toolshop():

    driver = webdriver.Chrome()

    try:
        driver.get(
            "https://practicesoftwaretesting.com"
        )

        assert "practicesoftwaretesting.com" in driver.current_url

    finally:
        driver.quit()