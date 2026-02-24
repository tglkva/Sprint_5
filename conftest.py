import pytest
import random
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from pages.login_page import LoginPage
from pages.main_page import MainPage
from all_locators.main_page import MainPageLocators
from all_locators.login_page import LoginPageLocators
from data_login import *
@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()


@pytest.fixture
def wait(driver):
    return WebDriverWait(driver, 10)  





    


