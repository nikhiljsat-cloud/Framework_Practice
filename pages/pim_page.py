from playwright.sync_api import Page
class Pimpage:
    def __init__(self,page:Page):
        self.page=page
    # web page elements
        self.pim_menu=page.get_by_role("link", name="PIM")
        self.pim_page_title=page.locator('//h6[contains(@class,"topbar-header-breadcrumb-module")]')
    # to check hype links
        self.hyp_links=page.locator("a[href], link[href]")
    #to click pim_menu
    def click_pim(self):
        self.pim_menu.click()

        
    
        
        
        
    