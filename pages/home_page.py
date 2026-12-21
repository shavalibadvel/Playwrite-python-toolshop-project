from playwright.sync_api import Page, expect
from pages.base_page import BasePage

class HomePage(BasePage):
    SEARCH_INPUT = '[data-test="search-query"]'
    SEARCH_SUBMIT = '[data-test="search-submit"]'
    PRODUCT_CARDS = 'a[data-test^="product-"]'
    ADD_TO_CART = '[data-test="add-to-cart"]'

    def __init__(self, page: Page):
        super().__init__(page)

    def open(self):
        self.page.goto("/")

    def search(self, keyword: str):
        self.page.locator(self.SEARCH_INPUT).fill(keyword)
        self.page.locator(self.SEARCH_SUBMIT).click()

    def expect_search_result(self, keyword: str):
        expect(self.page.get_by_text(f"Searched for: {keyword}")).to_be_visible()

    def expect_products_visible(self, min_count: int = 1):
        expect(self.page.locator(self.PRODUCT_CARDS)).not_to_have_count(0)

    def add_first_product_to_cart(self):
        first_card = self.page.locator(self.PRODUCT_CARDS).first
        first_card.click()
        self.page.click(self.ADD_TO_CART)
