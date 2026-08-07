from pages.dashboard import DashboardPage
from pages.login_page import LoginPage

def test_dashboard(page):
    login = LoginPage(page)
    dashboard = DashboardPage(page)
    login.load()
    login.login("Admin","admin123")
    dashboard.verify_headings()
    dashboard.verify_quick_launch()