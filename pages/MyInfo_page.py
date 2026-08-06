from playwright.sync_api import expect
class MyInfoPage:
    def __init__(self, page):
        self.page = page
        self.myinfo_menu = page.get_by_role("link", name= "My Info")
        self.personal_details = page.get_by_role("link", name = "Personal Details")
        self.first_name = page.locator("//input[@name='firstName']")
        self.attachment = page.locator("table tbody tr").count()
        self.add_row = page.locator("//button[normalize-space()='Add']")
        self.contact_details = page.get_by_role("link", name = "Contact Details")
        self.contact_details_heading = page.get_by_role("link", name = "Contact Details")
        self.city = page.locator("//label[text()='City']/following::div/input[@class='oxd-input oxd-input--active']").first
        self.submit_button = page.get_by_role("button", name="Save").first
        self.emergency_contact_details = page.get_by_role("link", name = "Emergency Contacts")
        self.add_emergency = page.locator("//button[normalize-space()='Add']").first
        self.emergency_name = page.locator("//label[text()='Name']/following::div/input[@class='oxd-input oxd-input--active']").first
        self.relationship = page.locator("//label[text()='Relationship']/following::div/input[@class='oxd-input oxd-input--active']").first
        self.home_telephone = page.locator("//label[text()='Home Telephone']/following::div/input[@class='oxd-input oxd-input--active']").first
        self.save_bt_emergency = page.locator("//button[normalize-space()='Save']")
        self.jobdetails = page.get_by_role("link", name = "Job")
        self.joinedDate = page.locator("//input[@placeholder='yyyy-dd-mm']")
        self.jobtitle = page.locator("//div[contains(text(),'HR Manager')]")
        self.jobcategory = page.locator("//div[contains(text(),'Officials and Managers')]")
        self.subunit = page.locator("//div[contains(text(),'Human Resources')]")
        self.location = page.locator("//div[contains(text(),'Texas R&D')]")
        self.employmentstatus = page.locator("//div[contains(text(),'Full-Time Permanent')]")
        self.employ_contract_checkbox = page.locator("//input[@type='checkbox']")
        self.contract_start_date = page.locator("//label[text()='Contract Start Date']")
        self.qualifications = page.get_by_role("link", name = "Qualifications")
        self.add_work_exp = page.locator("//button[normalize-space()='Add']").first
        self.record_work_exp = page.locator("table tbody tr").count()
        self.contract_date = page.locator("//label[text()='Contract Start Date']/ancestor::div[contains(@class,'oxd-input-group')]//input")
        self.contract_end_date = page.locator("//label[text()='Contract End Date']/ancestor::div[contains(@class,'oxd-input-group')]//input")
        self.contract_details = page.locator("//label[text()='Contract Details']/ancestor::div[contains(@class,'oxd-input-group')]//input")



    def myinfo_click(self):
        self.myinfo_menu.click()
        expect(self.page.get_by_role("heading", name="PIM")).to_be_visible()
        expect(self.personal_details).to_be_visible()
        first_name_value = self.first_name.input_value()
        if first_name_value == "":
            self.first_name.fill("Swathi")
            print("First Name after fill:", self.first_name.input_value())
        expect(self.first_name).not_to_have_value("")
        row_count1 = self.attachment
        if row_count1 > 0:
            print("personal records exist.")
        else:
            self.add_row.click()
            print("No Work personal records exist.")
    def contact_details_verify(self):
        self.contact_details.click()
        self.contact_details_heading.wait_for(state="visible")
        current_city = self.city.input_value()
        if current_city == "":
            self.city.fill("Chennai")
            print("City after fill:", self.city.input_value())
            self.submit_button.click()
            expect(self.page.get_by_text("Successfully Updated")).to_be_visible()           
        else:
            print("Current City:", current_city)    
        
        
    def emergency_contact_details_verify(self):
        self.emergency_contact_details.click()
        expect(self.page.get_by_role("heading", name="Assigned Emergency Contacts")).to_be_visible()
        self.add_emergency.click()
        expect(self.page.get_by_role("heading", name="Save Emergency Contact")).to_be_visible()
        self.emergency_name.fill("prakash")
        self.relationship.fill("Husband")
        telephone = self.home_telephone.input_value()
        if telephone == "":
            self.home_telephone.fill("1234567890")
        else:
            print("Current Home Telephone:", telephone)
            expect(self.page.get_by_text("At least one phone number is required")).to_be_visible() 
        self.save_bt_emergency.click()
    def job_details_verfiy(self):
        self.jobdetails.click()
        expect(self.page.get_by_role("heading", name= "Job Details"))
        expect(self.joinedDate).to_be_disabled()
        expect(self.jobtitle).to_be_visible()
        expect(self.jobcategory).to_be_visible()
        expect(self.subunit).to_be_visible()
        expect(self.location).to_be_visible()
        expect(self.employmentstatus).to_be_visible()
        expect(self.page.get_by_role("heading", name = "Attachments")).to_be_visible()
    def employment_contract_verify(self):
        self.employ_contract_checkbox.click()    
        expect(self.employ_contract_checkbox).to_be_checked()
        expect(self.contract_start_date).to_be_visible()
        expect(self.contract_date).to_be_disabled()
        expect(self.contract_end_date).to_be_disabled()
        expect(self.contract_details).to_be_disabled()


    def qualifications_verify(self):
        self.qualifications.click()
        expect(self.page.get_by_role("heading", name = "Qualifications")).to_be_visible()
        self.add_work_exp.click()
        row_count = self.record_work_exp
        if row_count > 0:
            print("Work Experience records exist.")
        else:
            self.add_work_exp.click()
            print("No Work Experience records exist.")
            expect(self.page.get_by_role("heading", name = "Add Work Experience")).to_be_visible()
            expect(self.contract_date).to_be_disabled()
            expect(self.contract_end_date).to_be_disabled()
            expect(self.contract_details).to_be_disabled()
            expect(self.page.get_by_text("Accepts up to 1MB")).to_be_visible()
