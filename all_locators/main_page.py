from selenium.webdriver.common.by import By

class MainPageLocators:

    PERSONAL_ACCOUNT_BUTTON = (By.XPATH, ".//p[text() = 'Личный Кабинет']") # Кнопка "Личный кабинет" на главной странице 
    LOGIN_ACCOUNT_BUTTON = (By.XPATH, ".//button[text() = 'Войти в аккаунт']") # Кнопка "Войти в аккаунт" на главной странице
    LOGO_BURGERS = (By. XPATH, ".//a[@class= 'active']") # Лого "Stellar Burgers" на главной странице