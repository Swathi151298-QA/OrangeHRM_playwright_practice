from pages.login_page import LoginPage
from pages.PIM_page import PIMPage
from pages.Leave_page import LeavePage

def test_login(page):
        login = LoginPage(page)
        pim = PIMPage(page)
        leavepage = LeavePage(page)
        login.load()
        login.login("Admin","admin123")

        pim.pim_click()
        pim.verify_employee_info()

        leavepage.click_leave()
        leavepage.list_leave()
        # assert dashboard.verify_system_user()



