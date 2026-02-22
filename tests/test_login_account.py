import time
from pages.login_page import LoginPage
from pages.main_page import MainPage
from pages.registration_page import RegistrationPage
from pages.recover_page import RecoverPage
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.by import By
from all_locators.main_page import MainPageLocators
from all_locators.login_page import LoginPageLocators
from all_locators.recover_page import RecoverPageLocators
from curl import *
from data_login import *


def test_main_page_button_login_account(driver):

    main_page = MainPage(driver)
    login_page = LoginPage(driver)
    main_page.open_main_page()
    main_page.click_login_account_button()
    login_page.login(EMAIL, PASSWORD_LOGIN)
    assert main_page.verify_successful_login()

def test_main_page_button_personal_account(driver):

    main_page = MainPage(driver)
    login_page = LoginPage(driver)
    main_page.open_main_page()
    main_page.click_personal_account_button()
    login_page.login(EMAIL, PASSWORD_LOGIN)
    assert main_page.verify_successful_login()

def test_registration_form_button_login(driver):

    registration_page = RegistrationPage(driver)
    login_page = LoginPage(driver)
    main_page = MainPage(driver)

    registration_page.open_registration_page()
    registration_page.click_login_button_registration_page()
    login_page.login(EMAIL, PASSWORD_LOGIN)
    assert main_page.verify_successful_login()

def test_login_page_recover_password_button(driver):

    login_page = LoginPage(driver)
    recover_page = RecoverPage(driver)
    main_page = MainPage(driver)

    login_page.open_login_page()
    login_page.click_recover_button()
    time.sleep(2)
    recover_page.click_recover_login_button()
    time.sleep(2)
    login_page.login(EMAIL, PASSWORD_LOGIN)
    assert main_page.verify_successful_login()
