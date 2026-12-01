import pytest
from pages.page_login import loginPage
from data.data import LOGIN_DATA
from utils.config import BASE_URL
from playwright.sync_api import expect

@pytest.fixture
def login(page):
    login_page = loginPage(page)
    page.goto(BASE_URL)
    login_page.clickSignupLogin()
    login_page.fillEmail(LOGIN_DATA["valid_user"]["email"])
    login_page.fillPassword(LOGIN_DATA["valid_user"]["password"])
    login_page.clickSubmitLogin()
    expect(login_page.validateLogin(LOGIN_DATA["valid_user"]["name"])).to_be_visible()
    return page