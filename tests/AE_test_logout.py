from pages.page_logout import logoutPage
from playwright.sync_api import expect

def test_logout_user(login):
    logout_page = logoutPage(login)
    logout_page.clickLogout()
    expect(logout_page.btnSignupLogin()).to_be_visible()