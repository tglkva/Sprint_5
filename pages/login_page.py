from pages.base_page import BasePage
from all_locators.login_page import LoginPageLocators
from urls import *
from data_login import *


class LoginPage(BasePage):

    def open_login_page(self):
        self.open(LOGIN_URL)

    def login(self, email, password_valid):
        self.type(LoginPageLocators.EMAIL_INPUT, email)
        self.type(LoginPageLocators.PASSWORD_INPUT, password_valid)
        self.click(LoginPageLocators.LOGIN_BUTTON)

    def click_recover_button(self):
        self.click(LoginPageLocators.RECOVER_PASSWORD_BUTTON)

    def verify_successful_login(self):
        expected_url_part = BASE_URL
        current_url = self.get_current_url() 

        return expected_url_part in current_url



