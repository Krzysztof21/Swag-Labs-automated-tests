import unittest
from selenium import webdriver
from base_test import BaseTest
from pages.base_page import BasePage
from pages.inventory.inventory_page import InventoryPage
from pages.login_page import LoginPage
import time

class TestInventory(BaseTest):
    def setUp(self):
        self.driver = webdriver.Chrome()
        self.login_page = LoginPage(self.driver)
        self.login_page.open()
        self.inventory_page = self.login_page.log_in('standard_user')

    def test_add_product_to_cart_from_inventory(self):
        self.inventory_page.add_first_product_to_cart()
        self.cart_page = self.inventory_page.go_to_cart()
        time.sleep(5)
        self.assertEqual('Sauce Labs Backpack', self.cart_page.get_first_item_name())

    def test_remove_product_from_cart(self):        
        self.inventory_page.add_first_product_to_cart()
        self.cart_page = self.inventory_page.go_to_cart()
        self.cart_page.remove_first_product_from_cart()
        time.sleep(5)
        self.assertTrue(self.cart_page.is_cart_empty())

if __name__ == "__main__":
    unittest.main()