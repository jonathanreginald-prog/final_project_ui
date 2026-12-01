from locators.locators import *

class logoutPage:
    def __init__(self, page):
        self.page = page

    def clickLogout(self):
        self.page.get_by_role(locator.btnLogout[0], name=locator.btnLogout[1]).click()

    def btnSignupLogin(self):
        return self.page.get_by_role(locator.btnsignupLogin[0], name=locator.btnSignupLogin[1])