from locators.locators import *

class productsPage:
    def __init__(self, page):
        self.page = page

    def clickProducts(self):
        self.page.get_by_role(locator.btnProducts[0], name=locator.btnProducts[1]).click()

    def fillSearch(self, product):
        self.page.get_by_placeholder(locator.txtSearch[0], exact=locator.txtSearch[1]).fill(product)

    def clickSubmitSearch(self):
        self.page.get_by_role(locator.btnSubmitSearch[0], name=locator.btnSubmitSearch[1]).click()

    def validateSearch(self, product):
        return self.page.get_by_text(f"SEARCHED PRODUCTS").is_visible() and self.page.get_by_text(f"{product}").is_visible()