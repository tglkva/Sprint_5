import random
import pytest
from pages.base_page import BasePage
from all_locators.registration_page import RegistrationPageLocators
from all_locators.login_page import LoginPageLocators
from urls import *
from data_login import *
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, StaleElementReferenceException


class RegistrationPage(BasePage):
        
        def open_registration_page(self):
            self.open(REGISTRATION_URL)

        def click_login_button_registration_page(self):
            self.click(RegistrationPageLocators.LOGIN_BUTTON_REGISTRATION)

        def click_register_button_registration_page(self):
             self.click(RegistrationPageLocators.REGISTER_BUTTON)

        def input_name(self, name):
            name_input = self.find(RegistrationPageLocators.NAME_INPUT)
            name_input.send_keys(name)
        
        def input_random_email(self):
            email = self.generate_random_email()
            email_field = self.find(RegistrationPageLocators.EMAIL_INPUT)
            email_field.clear()
            email_field.send_keys(email)
            return email

        def get_test_passwords(self):
            passwords = {
                '6_digits': self.generate_random_valid_password(6),
                '7_digits': self.generate_random_valid_password(7),
                '10_digits': self.generate_random_valid_password(10)
            }
            return passwords

        def get_test_passwords_invalid(self):
            passwords_invalid = {
                '1_digits': self.generate_random_passwords_invalid(1),
                '5_digits': self.generate_random_passwords_invalid(5)
            }
            return passwords_invalid


        def input_valid_password(self, password_valid):
            password_field = self.find(RegistrationPageLocators.PASSWORD_INPUT)
            password_field.clear()  
            password_field.send_keys(password_valid)

        def fill_registration_form(self, email, password_valid):
        
            email_field = self.find(RegistrationPageLocators.EMAIL_INPUT)
            email_field.clear()
            email_field.send_keys(email)

            password_field = self.find(RegistrationPageLocators.PASSWORD_INPUT)
            password_field.clear()
            password_field.send_keys(password_valid)

        def submit_registration(self):

            register_button = self.find(RegistrationPageLocators.REGISTER_BUTTON)
            register_button.click()


        def login_with_credentials(self, email, password):
            try:
                email_field = WebDriverWait(self.driver, 10).until(
                EC.element_to_be_clickable(LoginPageLocators.EMAIL_INPUT)
                )
                email_field.clear()
                email_field.send_keys(email)

                password_field = WebDriverWait(self.driver, 10).until(
                EC.element_to_be_clickable(LoginPageLocators.PASSWORD_INPUT)
                )
                password_field.clear()
                password_field.send_keys(password)

                login_button = WebDriverWait(self.driver, 10).until(
                EC.element_to_be_clickable(LoginPageLocators.LOGIN_BUTTON)
                )
                login_button.click()
            except StaleElementReferenceException:
 
                self.login_with_credentials(email, password)
        
        def verify_successful_registration_page(self):
            expected_url_part = BASE_URL
            current_url = self.get_current_url() 

            return expected_url_part in current_url

        def wait_for_registration_page(self):
            self.wait_for_url_contains(BASE_URL)

        def is_error_message_displayed(self):
            try:
                error_message = self.find(RegistrationPageLocators.ERROR_MESSAGE)
                return error_message.is_displayed()  
            except TimeoutException:
                return False

