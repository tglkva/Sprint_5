from pages.base_page import BasePage
from all_locators.login_page import LoginPageLocators
from curl import LOGIN_URL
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


