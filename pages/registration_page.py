import random
import pytest
from pages.base_page import BasePage
from all_locators.registration_page import RegistrationPageLocators
from all_locators.login_page import LoginPageLocators
from curl import *
from data_login import *


class RegistrationPage(BasePage):
        
        def open_registration_page(self):
            self.open(REGISTRATION_URL)

        def click_login_button_registration_page(self):
            self.click(RegistrationPageLocators.LOGIN_BUTTON_REGISTRATION)

        def click_register_button_registration_page(self):
             self.click(RegistrationPageLocators.REGISTER_BUTTON)

        def input_name(self):
            name_input = self.find(RegistrationPageLocators.NAME_INPUT)
            name_input.send_keys(NAME)

        def generate_random_email(self, base_name='tugolukova', random_year=(1, 99), domain="yandex.com"):
            random_num = random.randint(random_year[0], random_year[1])
            email = f"{base_name}{random_num}@{domain}"
            return email
        
        def input_random_email(self):
            email = self.generate_random_email()
            email_field = self.find(RegistrationPageLocators.EMAIL_INPUT)
            email_field.clear()
            email_field.send_keys(email)
            return email

        def generate_random_valid_password(self, digits = 6):
            password = ''.join([str(random.randint(0, 9)) for _ in range(digits)])
            return password

        def get_test_passwords(self):
            passwords = {
                '6_digits': self.generate_random_valid_password(6),
                '7_digits': self.generate_random_valid_password(7),
                '10_digits': self.generate_random_valid_password(10)
            }
            return passwords
        
        def generate_random_passwords_invalid(self, digits = 1):
            password_invalid = ''.join([str(random.randint(0, 9)) for _ in range(digits)])
            return password_invalid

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

        def fill_registration_form(self, name, email, password_valid):
            name_field = self.find(RegistrationPageLocators.NAME_INPUT)
            name_field.clear()
            name_field.send_keys(name)
        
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
        
            email_field = self.find(LoginPageLocators.EMAIL_INPUT)
            email_field.clear()
            email_field.send_keys(email)
    
            password_field = self.find(LoginPageLocators.PASSWORD_INPUT)
            password_field.clear()
            password_field.send_keys(password)

            login_button = self.find(LoginPageLocators.LOGIN_BUTTON)
            login_button.click()
        
        def verify_successful_login(self):
            current_url = self.driver.current_url
            expected_url_part = "https://stellarburgers.education-services.ru/"

            if expected_url_part in current_url:
                return True
            else:
                return False

