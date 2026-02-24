import time
from pages.main_page import MainPage
from pages.personal_account_page import PersonalAccountPage
from all_locators.personal_account_page import PersonalAccountPageLocators
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.by import By
from urls import *



class TestPersonalAccountPage:


    def test_transition_personal_account_page_from_main_page(self, driver):

        main_page = MainPage(driver)

        main_page.open_main_page()
        main_page.click_personal_account_button()

        assert main_page.verify_successful_main_page()

    def test_transition_constructor_from_personal_account_page(self, driver):

        personal_account_page = PersonalAccountPage(driver)
        main_page = MainPage(driver)

        main_page.open_main_page()
        main_page.click_personal_account_button()
        personal_account_page.click(PersonalAccountPageLocators.CONSTRUCTOR_BUTTON)
        current_url = driver.current_url

        assert current_url == BASE_URL

    def test_log_out_from_personal_account_page(self, driver):

        personal_account_page = PersonalAccountPage(driver)
        main_page = MainPage(driver)
        main_page.open_main_page()
        main_page.click_personal_account_button()
        personal_account_page.logout()
        current_url = driver.current_url

        assert current_url == LOGIN_URL

    def test_transition_logo(self, driver):

        personal_account_page = PersonalAccountPage(driver)
        main_page = MainPage(driver)

        main_page.open_main_page()
        main_page.click_personal_account_button()
        personal_account_page.go_logo()

        assert driver.current_url == BASE_URL