from pages.recruitmet_page import RecruitementPage
from pages.login_page import LoginPage


def test_recruitment(page):
    login2 = LoginPage(page)
    recruitment = RecruitementPage(page)
    login2.load()
    login2.login("Admin", "admin123")
    recruitment.Recruitment_test()

