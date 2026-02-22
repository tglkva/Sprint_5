from pages.base_page import BasePage
from all_locators.main_page import MainPageLocators
from curl import *

class MainPage(BasePage):

        def open_main_page(self):
            self.open(BASE_URL)

        def open_personal_account_page(self):
            self.open(PERSONAL_ACCOUNT)

        def click_personal_account_button(self):
            self.click(MainPageLocators.PERSONAL_ACCOUNT_BUTTON)

        def click_login_account_button(self):
            self.click(MainPageLocators.LOGIN_ACCOUNT_BUTTON)

        def verify_successful_login(self):
            current_url = self.driver.current_url
            expected_url_part = "https://stellarburgers.education-services.ru/"

            if expected_url_part in current_url:
                return True
            else:
                return False

        
