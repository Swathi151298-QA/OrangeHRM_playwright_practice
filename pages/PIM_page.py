from playwright.sync_api import expect
class PIMPage:
    def __init__(self,page):
        self.page = page
        self.pim_menu = page.get_by_role("link", name = "PIM")
        self.employee_info = page.get_by_role("heading", name ="Employee Information")

    def pim_click(self):
        self.pim_menu.click()
    def verify_employee_info(self):
        self.employee_info.wait_for(state="visible")
        expect(self.employee_info).to_be_visible()
        self.employee_info.scroll_into_view_if_needed()


