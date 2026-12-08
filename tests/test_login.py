import pytest
from playwright.sync_api import expect
from test_data.login_data import username,password

@pytest.mark.smoke
def test_valid_login(login_page):
    login_page.enter_username(username)
    login_page.enter_password(password)
    login_page.click_login()
 # Verify successful login
    expect(
        login_page.page.get_by_role("heading", name="Dashboard")
    ).to_be_visible()