
import pytest


# @pytest.mark.parametrize(
#     "user_key",
#     [
#         "invalid_password_user",
#         "unknown_user"
#     ]
# )

# def test_login_with_invalid_credentials(login_page, test_data, user_key):
#     user = test_data[user_key]

#     login_page.login(user["email"], user["password"])

#     assert login_page.is_error_message_visible()
#     assert login_page.get_error_message().strip() != ""

@pytest.mark.smoke
@pytest.mark.p1
def test_login_with_valid_credentials(login_page, test_data):
    user = test_data["valid_user"]

    login_page.login(user["email"], user["password"])

    print("\nCurrent URL:", login_page.driver.current_url)

    if login_page.is_error_message_visible():
        print("Login error:", login_page.get_error_message())
    else:
        print("No login error message appeared.")

@pytest.mark.regression
@pytest.mark.p2
def test_login_with_empty_fields(login_page):
    login_page.click_login()

    assert "/auth/login" in login_page.driver.current_url
