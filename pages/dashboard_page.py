from playwright.sync_api import expect
class DashBoardPage:

    def __init__(self, page):
        self.page = page
        self.admin_menu = page.get_by_role("link", name="Admin")
        self.system_user = page.get_by_role("heading", name="System Users")

    def click_admin(self):
        self.admin_menu.click()

    def verify_system_user(self):
        expect(self.system_user).to_be_visible()