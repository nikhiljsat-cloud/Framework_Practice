from pages.Home_page import HomePage
from playwright.sync_api import expect

def test_validate_admin_status_dropdown(authenticated_page):
    home_page= HomePage(authenticated_page)
    home_page.click_admin()
    home_page.verify_admin_page()
    home_page.click_status_dropdown()
    status_options = home_page.get_status_options()
    expect(status_options).to_have_count(3)
    expect(status_options).to_have_text(
        ["-- Select --","Enabled", "Disabled"]
    )
    