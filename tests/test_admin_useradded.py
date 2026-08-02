from pages.admin_user_added import AdminUserAdd
from pages.login_page import LoginPage
from pages.admin_page import AdminPage
import time
import random

def test_admin_user_added(page): 
    loginfirst = LoginPage(page)
    admin = AdminPage(page)
    admin_user = AdminUserAdd(page)
    loginfirst.load()
    loginfirst.login("Admin","admin123")
    admin.click_admin()

    admin_user.click_add_button()
    admin_user.enter_employee_name_text("Charles")
    admin_user.user_role_list(role="Admin")
    admin_user.select_status_list(statuss="Enabled")
    
    username =  f"swa{int(time.time())}"
    admin_user.enter_username1(username)
    print(username)
    password = f"John@{random.randint(1000,9999)}"
    admin_user.enter_pwd(password)   
    admin_user.enter_confirm_pwd(password)
    admin_user.click_save_button()