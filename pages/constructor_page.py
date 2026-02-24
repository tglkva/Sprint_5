from pages.base_page import BasePage
from all_locators.constructor_page import ConstructorLocators
from urls import *


class ConstructorPage(BasePage):

    def open_constructor_page(self):
           self.open(BASE_URL)
    def click_buns(self):
            self.click(ConstructorLocators.BUNS_BUTTON)

    def click_sauces(self):
            self.click(ConstructorLocators.SAUCES_BUTTON)

    def click_fillings(self):
            self.click(ConstructorLocators.FILLINGS_BUTTON)