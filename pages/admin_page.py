from playwright.sync_api import expect
class AdminPage:

    def __init__(self, page):
        self.page = page
        self.admin_menu = page.get_by_role("link", name="Admin")
        #self.system_user = page.get_by_role("heading", name="System Users")
        self.text_username = page.locator("//label[text()='Username']/following::div/input[@class='oxd-input oxd-input--active']")
        self.user_role_dropdown = page.locator("//label[text()='User Role']/ancestor::div[contains(@class,'oxd-input-group')]//div[@class='oxd-select-text oxd-select-text--active']")
        self.status_dropdown = page.locator("//div[contains(text(),'-- Select --')]")
        self.search_button = page.locator("//button[@type='submit']")


    def click_admin(self):
        self.admin_menu.click()
    def enter_username(self, username):
        self.text_username.fill(username)
    def select_user_role(self, role):
        self.user_role_dropdown.click()
        self.page.get_by_role("option", name=role).click()
    def select_status(self, status):
        self.status_dropdown.click()
        self.page.get_by_role("option", name=status).click()
    def search_button_click(self):
        self.search_button.click()
        expect(self.page.get_by_text("Record Found")).to_be_visible() 