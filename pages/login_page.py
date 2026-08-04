class LoginPage:

    def __init__(self, page):
        self.page = page
        
    def load(self):
        self.page.goto("https://opensource-demo.orangehrmlive.com/")
        

    def login(self,user,pwd):      
        self.page.get_by_placeholder("Username").fill(user)
        self.page.get_by_placeholder("Password").fill(pwd)
        self.page.get_by_role("button", name="Login").click()

    
    
    
    