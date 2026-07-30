
from pages.admin_page import AdminPage
from pages.login_page import LoginPage

def test_admin_title(page):
    login= LoginPage(page)
    login.load()
    login.login("Admin","admin123")
    dashboard = AdminPage(page)    
    
    page.wait_for_url("**/dashboard/**")
    dashboard.click_admin()
    #dashboard.verify_system_user()
    dashboard.enter_username("user_123")
    print("****************Entered username in Admin page**************")

