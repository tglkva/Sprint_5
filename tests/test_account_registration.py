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

@pytest.mark.parametrize("password_valid", ['6_digits', '7_digits', '10_digits'])

def test_registration_valid_password(driver, password_valid):
    registration_page = RegistrationPage(driver)
    main_page = MainPage(driver)
    email = registration_page.generate_random_email()
    test_passwords = registration_page.get_test_passwords()
    password = test_passwords[password_valid]
    registration_page.open_registration_page()
    time.sleep(2)
    registration_page.fill_registration_form(NAME, email, password)
    registration_page.submit_registration()
    time.sleep(2)
    registration_page.login_with_credentials(email, password)
    assert main_page.verify_successful_login()


@pytest.mark.parametrize("passwords_invalid", [ '1_digits', '5_digits'])
def test_registration_password_invalid(driver, passwords_invalid):
    registration_page = RegistrationPage(driver)
    main_page = MainPage(driver)
    test_passwords = registration_page.get_test_passwords_invalid()
    password = test_passwords[passwords_invalid]
    registration_page.open_registration_page()
    time.sleep(2)
    registration_page.fill_registration_form(NAME, EMAIL, password)
    registration_page.submit_registration()
    error_message = registration_page.find(RegistrationPageLocators.ERROR_MESSAGE)
    assert error_message.is_displayed()

