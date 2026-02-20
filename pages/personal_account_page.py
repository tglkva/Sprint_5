from pages.base_page import BasePage
from all_locators.personal_account_page import PersonalAccountPageLocators
from selenium.webdriver.support import expected_conditions as EC
from curl import *

class PersonalAccountPage(BasePage):
    
    def open_personal_account(self):
        self.open(PERSONAL_ACCOUNT)

    def go_to_constructor(self):
        self.click(PersonalAccountPageLocators.CONSTRUCTOR_BUTTON)

    def logout(self):
        self.click(PersonalAccountPageLocators.EXIT_BUTTON)

    def go_logo(self):
        self.click(PersonalAccountPageLocators.STELLAR_BURGERS_LOGO)

    def go_main_page_verify(self):
        current_url = self.driver.current_url
        expected_url_part = "https://stellarburgers.education-services.ru/"

        if expected_url_part in current_url:
            return True
        else:
            return False

    

    