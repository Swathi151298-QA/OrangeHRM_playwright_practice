from playwright.sync_api import expect
class RecruitementPage:
    def __init__(self, page):
        self.page = page
        self.recruitmnt_click = page.get_by_role("link",name = "Recruitment")
        self.candidates = page.get_by_role("heading", name = "Candidates")


    def Recruitment_test(self):
        self.recruitmnt_click.click()
        expect(self.candidates).to_be_visible()
