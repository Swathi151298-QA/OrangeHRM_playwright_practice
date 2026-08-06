from pages.MyInfo_page import MyInfoPage
from pages.login_page import LoginPage

def test_myinfo_page(page):
    login1 = LoginPage(page)
    profile = MyInfoPage(page)
    login1.load()
    login1.login("Admin", "admin123")
    profile.myinfo_click()
    profile.contact_details_verify()
    profile.emergency_contact_details_verify()
    profile.job_details_verfiy()
