import pytest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from pages.base_page import BasePage
from pages.constructor_page import ConstructorPage
from all_locators.constructor_page import ConstructorLocators


class TestConstructionPage:


    @pytest.mark.parametrize(
        'section_name, button_locator, text_locator, expected_text', 
        [
            ("sauces", ConstructorLocators.SAUCES_BUTTON, ConstructorLocators.SAUCES_TEXT, 'Соусы'),
            ("buns", ConstructorLocators.BUNS_BUTTON, ConstructorLocators.BUNS_TEXT,'Булки'),
            ("fillings", ConstructorLocators.FILLINGS_BUTTON, ConstructorLocators.FILLINGS_TEXT,'Начинки')
        ]
    )

    def test_transition_to_section_text(self, driver, section_name, button_locator, text_locator, expected_text):

        constructor_page = ConstructorPage(driver)

        constructor_page.open_constructor_page()
        section_button = constructor_page.find(button_locator)
        section_button.click()
        section_text_element = constructor_page.find(text_locator)

        assert section_text_element.text == expected_text

    