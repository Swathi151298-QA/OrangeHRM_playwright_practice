
from pages.admin_page import AdminPage
from pages.login_page import LoginPage

def test_admin_title(page):
    login= LoginPage(page)
    login.load()
    login.login("Admin","admin123")
    page.wait_for_url("**/dashboard/**")
    admin = AdminPage(page)    
    
    
    admin.click_admin()
    #admin.verify_system_user()
    admin.enter_username("Admin")
    print("******Entered username in Admin page*****")
    admin.select_user_role(role="Admin")
    print("******Selected user role in Admin page*****")
    admin.enter_employee_name(employee_name="manda")
    print("******Entered employee name in Admin page*****")
    admin.select_status(status="Enabled")
    print("******Selected status in Admin page*****")
    admin.search_button_click()
    print("******Clicked search button in Admin page*****")

