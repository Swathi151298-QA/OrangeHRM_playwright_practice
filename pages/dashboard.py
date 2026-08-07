from playwright.sync_api import expect

class DashboardPage:
    def __init__(self, page):
        self.page =  page
        self.timework = page.locator("//p[text()='Time at Work']")
        self.myactions = page.locator("//p[text()='My Actions']")
        self.action_items = page.locator("//div[contains(@class,'orangehrm-todo-list-item')]")
        self.quick_launch = page.locator("//p[text()='Quick Launch']")
        self.quick_launch_items = page.locator("//div[@class='orangehrm-quick-launch-heading']")
        self.latest_post = page.locator("//p[text()='Buzz Latest Posts']")
        self.latest_post_items = page.locator("//div[@class='orangehrm-buzz-widget-header']")
        self.employe_leave_today = page.locator("//p[text()='Employees on Leave Today']")
        self.employeedistunit = page.locator("//p[text()='Employee Distribution by Sub Unit']")
        self.employedistlocation = page.locator("//p[text()='Employee Distribution by Location']")

    def verify_headings(self):
        expect(self.timework).to_be_visible()
        expect(self.myactions).to_be_visible()
        expect(self.action_items.first).to_be_visible()
        count = self.action_items.count()
        print("Total Actions:", count)
        for i in range(count):
            print(self.action_items.nth(i).text_content())
    def verify_quick_launch(self):
        expect(self.quick_launch).to_be_visible()         
        expect(self.quick_launch_items.first).to_be_visible(timeout=10000)      
        count1 = self.quick_launch_items.count()
        print("Total Quick Launch Options:", count1)        
        for i in range(count1):
            print(self.quick_launch_items.nth(i).text_content().strip())
        expect(self.latest_post).to_be_visible()
        expect(self.employe_leave_today).to_be_visible()
        expect(self.employeedistunit).to_be_visible()
        expect(self.employedistlocation).to_be_visible()    


