from pages.base_page import BasePage
from all_locators.personal_account_page import PersonalAccountPageLocators
from selenium.webdriver.support import expected_conditions as EC
from urls import *

class PersonalAccountPage(BasePage):
    
    def open_personal_account(self):
        self.open(PERSONAL_ACCOUNT)

    def go_to_constructor(self):
        self.click(PersonalAccountPageLocators.CONSTRUCTOR_BUTTON)

    def logout(self):
        logout_button = self.wait_for_element(PersonalAccountPageLocators.EXIT_BUTTON, timeout=15)
        logout_button.click()


    def go_logo(self):
        logo_element = self.wait_for_element(PersonalAccountPageLocators.STELLAR_BURGERS_LOGO, timeout=15)
        logo_element.click()

    def verify_successful_personal_account_page(self):
            expected_url_part = BASE_URL
            current_url = self.get_current_url() 

            return expected_url_part in current_url

    def wait_for_personal_account_page(self):
            self.wait_for_url_contains(BASE_URL)

    

    