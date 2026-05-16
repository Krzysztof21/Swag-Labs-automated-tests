from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from ..base_page import BasePage
from ..checkout.address_page import AddressPage

class CartPage(BasePage):
    
    def get_first_item_name(self):
        return super().wait_and_find(*(By.XPATH, "//div[@class='cart_item']//div[@class='inventory_item_name']")).text
    
    def remove_first_product_from_cart(self):
        super().wait_and_find(*(By.XPATH, "//div[@class='cart_item']//button")).click()

    def go_to_checkout(self):
        super().wait_and_find(*(By.ID, "checkout")).click()
        return AddressPage(self.driver)

    def is_cart_empty(self):
        try:
            super().wait_and_find(*(By.CLASS_NAME, "shopping_cart_badge"), timeout=1)
        except TimeoutException:
            return True