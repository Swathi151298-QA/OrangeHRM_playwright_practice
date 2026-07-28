class LeavePage:
    def __init__(self,page):
        self.page = page
        self.leave_click = page.get_by_role("link", name="Leave")
        self.leave_list = page.get_by_role("heading", name = "Leave List")

    def click_leave(self):
        self.leave_click.click()
    def list_leave(self):
        self.leave_list.wait_for(state = "visible")        
        return self.leave_list.is_visible()


        