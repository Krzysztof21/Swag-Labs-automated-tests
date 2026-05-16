from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from ..base_page import BasePage

class AddressPage(BasePage):
    
    def enter_valid_address(self):
        super().wait_and_find(*(By.ID, 'first-name')).send_keys("John")
        super().wait_and_find(*(By.ID, 'last-name')).send_keys("Smith")
        super().wait_and_find(*(By.ID, 'postal-code')).send_keys("11-222")

    def continue_next(self):
        super().wait_and_find(*(By.ID, 'continue')).click()

    def am_i_on_address_page(self):
        return True if "checkout-step-one" in self.driver.current_url else False