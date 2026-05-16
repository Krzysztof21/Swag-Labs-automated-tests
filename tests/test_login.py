import unittest
from selenium import webdriver
from base_test import BaseTest
from pages.base_page import BasePage
from pages.login_page import LoginPage
import time

class TestLogin(BaseTest):
    def setUp(self):
        self.driver = webdriver.Chrome()
        self.login_page = LoginPage(self.driver)

    def test_login_standard_user(self):
        self.login_page.open()
        self.inventory_page = self.login_page.log_in('standard_user')
        time.sleep(5)
        self.assertTrue(self.inventory_page.is_user_logged_in())


if __name__ == "__main__":
    unittest.main()