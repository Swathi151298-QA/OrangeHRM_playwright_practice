from playwright.sync_api import expect
class MyInfoPage:
    def __init__(self, page):
        self.page = page
        self.myinfo_menu = page.get_by_role("link", name= "My Info")
        self.first_name = page.locator("//input[@name='firstName']")
        self.attachment = page.locator("//span[@class='oxd-text oxd-text--span']")

    def myinfo_click(self):
        self.myinfo_menu.click()
        expect(self.page.get_by_role("heading", name="PIM")).to_be_visible()
        expect(self.first_name).not_to_have_value("")
        expect(self.attachment).to_be_visible()