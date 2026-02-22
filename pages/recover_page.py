from pages.base_page import BasePage
from all_locators.recover_page import RecoverPageLocators
from curl import *

class RecoverPage(BasePage):
    def click_recover_login_button(self):
            self.click(RecoverPageLocators.LOGIN_BUTTON_RECOVER)