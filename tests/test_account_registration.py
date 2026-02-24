import pytest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from pages.base_page import BasePage
from pages.main_page import MainPage
from pages.registration_page import RegistrationPage
from all_locators.registration_page import RegistrationPageLocators
from data_login import *
from helpers import *

class TestAccountRegistration:

    PASSWORD_LENGTH_VALID = {
        '6_digits': 6,
        '7_digits': 7,
        '10_digits': 10
    }

    @pytest.mark.parametrize("password_valid", ['6_digits', '7_digits', '10_digits'])


    def test_registration_valid_password(self, driver, password_valid):
        registration_page = RegistrationPage(driver)
        main_page = MainPage(driver)

        registration_page.open_registration_page()
        name_input = registration_page.wait_for_element(RegistrationPageLocators.NAME_INPUT)
        name_input.send_keys('Анастасия')
        email = generate_random_email()
        length = self.PASSWORD_LENGTH_VALID.get(password_valid)
        password = generate_random_valid_password(length)
        registration_page.fill_registration_form(email, password)
        registration_page.submit_registration()
        registration_page.login_with_credentials(email, password)

        assert main_page.verify_successful_main_page()

    PASSWORD_LENGTH_INVALID = {
        '1_digits': 1,
        '5_digits': 5
    }

    @pytest.mark.parametrize("passwords_invalid", [ '1_digits', '5_digits'])

    def test_registration_password_invalid(self, driver, passwords_invalid):

        registration_page = RegistrationPage(driver)
        main_page = MainPage(driver)

        registration_page.open_registration_page()
        name_input = registration_page.wait_for_element(RegistrationPageLocators.NAME_INPUT)
        name_input.send_keys('Анастасия')
        email = generate_random_email()
        length = self.PASSWORD_LENGTH_INVALID.get(passwords_invalid)
        password = generate_random_valid_password(length)
        registration_page.fill_registration_form(email, password)
        registration_page.submit_registration()
        error_message = registration_page.find(RegistrationPageLocators.ERROR_MESSAGE)
        
        assert registration_page.is_error_message_displayed()

