from locators.locators import *

class loginPage:
    def __init__(self, page):
        self.page = page

    def clickSignupLogin(self):
        self.page.get_by_role(locator.btnSignupLogin[0], name=locator.btnSignupLogin[1]).click()

    def fillEmail(self, email):
        self.page.get_by_test_id(locator.loginEmail[0]).fill(email)

    def fillPassword(self, password):
        self.page.get_by_test_id(locator.loginPassword[0]).fill(password)

    def clickSubmitLogin(self):
        self.page.get_by_role(locator.btnLogin[0], name=locator.btnLogin[1]).click()

    def validateLogin(self, name):
        return self.page.get_by_text(f"Logged in as {name}").is_visible()

    def errorMessage(self):
        return self.page.get_by_text("Your email or password is incorrect!")