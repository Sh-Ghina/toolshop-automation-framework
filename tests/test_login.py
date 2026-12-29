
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

@pytest.mark.regression
@pytest.mark.p1
def test_login_with_valid_credentials(login_page, test_data):
    user = test_data["valid_user"]

    login_page.login(user["email"], user["password"])

    assert not login_page.is_error_message_visible(), (
        "Valid login credentials were rejected: "
        f"{login_page.get_error_message()}"
    )
    assert "login" not in login_page.driver.current_url.lower()

@pytest.mark.regression
@pytest.mark.p2
def test_login_with_empty_fields(login_page):
    login_page.click_login()

    assert "/auth/login" in login_page.driver.current_url
