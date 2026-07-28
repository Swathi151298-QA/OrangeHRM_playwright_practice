from pages.login_page import LoginPage

def test_dashboard_title(page):

    login = LoginPage(page)

    login.load()

    assert "OrangeHRM" in page.title()