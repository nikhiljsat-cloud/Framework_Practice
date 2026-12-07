from playwright.sync_api import Page, expect
class HomePage:
    def __init__(self,page:Page):
        self.page=page
        #left side menu
        self.admin_menu=page.get_by_role("link", name="Admin")
        #Admin page elements
        self.system_users_heading = page.get_by_role(
            "heading", name="System Users"
        )
        # Status dropdown
        self.status_dropdown = (
        page.locator(".oxd-input-group").filter(has=page.get_by_text("Status", exact=True)).locator(".oxd-select-text")
)
    def click_admin(self):
        self.admin_menu.click()
    def verify_admin_page(self):
        expect(self.system_users_heading).to_be_visible()
    def click_status_dropdown(self):
        self.status_dropdown.click()
    def get_status_options(self):
        return self.page.locator(".oxd-select-option")