from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from .base_page import BasePage
from .inventory.inventory_page  import InventoryPage
import time 

class LoginPage(BasePage):

    def log_in(self, user_type):
        if user_type == 'standard_user':
            username = 'standard_user'
            password = 'secret_sauce'
        else:
            pass
        super().wait_and_find(*(By.ID, 'user-name')).send_keys(username)
        super().wait_and_find(*(By.ID, 'password')).send_keys(password)
        #time.sleep(5)
        super().wait_and_find(*(By.ID, 'login-button')).click()
        return InventoryPage(self.driver)
        

    

