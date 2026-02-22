import pytest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from pages.base_page import BasePage
from pages.constructor_page import ConstructorPage
from all_locators.constructor_page import ConstructorLocators

def test_transition_to_sauces_text(driver):
    constructor_page = ConstructorPage(driver)
    constructor_page.open_constructor_page()
    constructor_page.click_sauces()
    time.sleep(2)
    element = constructor_page.find(ConstructorLocators.SAUCES_TEXT)
    time.sleep(2)
    assert element.is_displayed()

def test_transition_to_buns_text(driver):
    constructor_page = ConstructorPage(driver)
    constructor_page.open_constructor_page()
    constructor_page.click_fillings()
    constructor_page.click_buns()
    time.sleep(2)
    element = constructor_page.find(ConstructorLocators.BUNS_TEXT)
    time.sleep(2)
    assert element.is_displayed()

def test_transition_to_fillings_text(driver):
    constructor_page = ConstructorPage(driver)
    constructor_page.open_constructor_page()
    constructor_page.click_fillings()
    time.sleep(2)
    element = constructor_page.find(ConstructorLocators.FILLINGS_TEXT)
    time.sleep(2)
    assert element.is_displayed()