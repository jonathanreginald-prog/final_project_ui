from pages.page_product import productsPage
from data.data import SEARCH_DATA
from utils.config import BASE_URL
from playwright.sync_api import expect

def test_search_product(page):
    products_page = productsPage(page)
    page.goto(BASE_URL)
    products_page.clickProducts()
    products_page.fillSearch(SEARCH_DATA["valid_product"]["name"])
    products_page.clickSearch()
    expect(products_page.validateSearch(SEARCH_DATA["valid_product"]["name"])).to_be_visible()


def test_search_invalid_product(page):
    products_page = productsPage(page)
    page.goto(BASE_URL)
    products_page.clickProducts()
    products_page.fillSearch(SEARCH_DATA["invalid_product"]["name"])
    products_page.clickSearch()
    expect(products_page.validateSearch(SEARCH_DATA["invalid_product"]["name"])).to_be_visible()

def test_search_empty_product(page):
    products_page = productsPage(page)
    page.goto(BASE_URL)
    products_page.clickProducts()
    products_page.fillSearch(SEARCH_DATA["empty_product"]["name"])
    products_page.clickSearch()
    expect(products_page.validateSearch(SEARCH_DATA["empty_product"]["name"])).to_be_visible()