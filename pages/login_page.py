from playwright.sync_api import Page

class LoginPage:
    def __init__(self,page:Page):
        self.page=page
        # Login page web elements
        self.username_input = page.locator('input[name="username"]')
        self.password_input = page.locator('input[name="password"]')
        self.login_button = page.get_by_role("button", name="Login")
        self.forgot_password_link = page.get_by_text(
            "Forgot your password?"
        )
        
        # Page Actions
    def enter_username(self, username):
            self.username_input.fill(username)
            
    def enter_password(self, password):
             self.password_input.fill(password)
             
    def click_login(self):
            self.login_button.click()
