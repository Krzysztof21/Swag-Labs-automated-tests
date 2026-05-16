from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from ..base_page import BasePage
from .cart_page import CartPage

class InventoryPage(BasePage):
    
    def is_user_logged_in(self):
        title = super().wait_and_find(*(By.CLASS_NAME, 'title')).text
        return True if title == 'Products' else False
        
    def add_first_product_to_cart(self):
        super().wait_and_find(*(By.XPATH, "//div[@class='inventory_item']//button")).click()

    def go_to_cart(self):
        super().wait_and_find(*(By.CLASS_NAME, "shopping_cart_link")).click()
        return CartPage(self.driver)

