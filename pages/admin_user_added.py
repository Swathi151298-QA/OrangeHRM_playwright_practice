from playwright.sync_api import expect
class AdminUserAdd:
    def __init__(self, page):
        self.page = page
        self.add_button = page.get_by_role("button", name=" Add ")
        self.user_role = page.locator("//label[text()='User Role']/ancestor::div[contains(@class,'oxd-input-group')]//div[contains(@class,'oxd-select-text')]").first
        self.select_status = page.locator("//div[contains(text(),'-- Select --')]")
        self.employee_name_text = page.get_by_placeholder("Type for hints...")
        self.txt_username = page.locator("//label[text()='Username']/ancestor::div[contains(@class,'oxd-input-group')]//input")
        self.enter_password = page.locator("//label[text()='Password']/ancestor::div[contains(@class,'oxd-input-group')]//input")
        self.confirm_password = page.locator("//label[text()='Confirm Password']/ancestor::div[contains(@class,'oxd-input-group')]//input")
        self.save_button = page.get_by_role("button", name=" Save ")

    def click_add_button(self):
        self.add_button.click()
        expect(self.page.get_by_role("heading", name= "Admin")).to_be_visible()
        
    def user_role_list(self, role):
        self.user_role.click()
        self.page.get_by_role("option", name=role).click()  

    def select_status_list(self, statuss):
        self.select_status.click()
        self.page.get_by_role("option", name=statuss).click()

    def enter_employee_name_text(self, employee_name):
        self.employee_name_text.click()
        self.employee_name_text.fill(employee_name)
        suggestion = self.page.get_by_text("Charles Carter", exact=True)
        expect(suggestion.first).to_be_visible(timeout=10000)
        suggestion.first.click()
        expect(suggestion).not_to_be_visible(timeout=5000)
          
    def enter_username1(self, username):
        self.txt_username.fill(username)
    def enter_pwd(self, password):
        self.enter_password.fill(password)
    def enter_confirm_pwd(self, confirm_password):
        self.confirm_password.fill(confirm_password) 
    def click_save_button(self):
        self.save_button.click()
        expect(self.page.get_by_text("Successfully Saved")).to_be_visible()       

