import unittest
from selenium import webdriver
from pages.base_page import BasePage
from pages.login_page import LoginPage
from pages.inventory.inventory_page import InventoryPage
from pages.inventory.cart_page  import CartPage
from base_test import BaseTest
import time

class TestCheckout(BaseTest):
    def setUp(self):
        self.driver = webdriver.Chrome()
        self.login_page = LoginPage(self.driver)
        self.login_page.open()
        self.inventory_page = self.login_page.log_in('standard_user')

    def test_checkout_no_address(self):
        self.inventory_page.add_first_product_to_cart()
        self.cart_page = self.inventory_page.go_to_cart()
        self.address_page = self.cart_page.go_to_checkout()
        self.address_page.continue_next()
        time.sleep(5)
        self.assertTrue(self.address_page.am_i_on_address_page())

if __name__ == "__main__":
    unittest.main()