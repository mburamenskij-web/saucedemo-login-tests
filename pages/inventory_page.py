from pages.base_page import BasePage

class InventoryPage(BasePage):
    URL = "https://www.saucedemo.com/inventory.html"

    def __init__(self, page):
        super().__init__(page)
        self.title = self.page.locator(".title")
        self.inventory_list = self.page.locator(".inventory_list")

    def is_opened(self):
        return self.page.url == self.URL and self.title.is_visible()
