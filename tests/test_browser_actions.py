from pages.login_page import LoginPage
from pages.Leave_page import LeavePage
from pages.PIM_page import PIMPage

def test_actions(page):
    login = LoginPage(page)
    leavepage = LeavePage(page)
    pimpage = PIMPage(page)
    login.load()
    login.login("Admin","admin123")
    page.wait_for_url("**/dashboard/**")
    leavepage.click_leave()
    leavepage.list_leave()
    page.screenshot(path="reports/leave_page_screenshot.png", full_page=True)
    pimpage.pim_click()
    pimpage.verify_employee_info()
    print("****************Scrolled to Employee Information section**************")