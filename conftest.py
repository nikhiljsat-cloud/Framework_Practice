import pytest
from playwright.sync_api import sync_playwright
from config.config import LOGIN_URL
from pages.login_page import LoginPage

@pytest.fixture(scope="session")
def browser():
       with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=False,
            slow_mo=1000
        )
        yield browser
        browser.close()

@pytest.fixture
def page(browser):
    page = browser.new_page()
    yield page
    page.close()
    
@pytest.fixture
def login_page(page):
       page.goto(LOGIN_URL)
       return LoginPage(page)
   
@pytest.fixture
def authenticated_page(page):
    page.goto(LOGIN_URL)
    login = LoginPage(page)
    login.enter_username("Admin")
    login.enter_password("admin123")
    login.click_login()
    return page