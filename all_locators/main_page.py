from selenium.webdriver.common.by import By

class MainPageLocators:

    PERSONAL_ACCOUNT_BUTTON = (By.XPATH, ".//div[@id='root']/div/header/nav/a/p") # Кнопка "Личный кабинет" на главной странице 
    LOGIN_ACCOUNT_BUTTON = (By.XPATH, ".//div[@id='root']/div/main/section[2]/div/button") # Кнопка "Войти в аккаунт" на главной странице
    LOGO_BURGERS = (By. XPATH, "//*[@id='root']/div/header/nav/div/a/svg") # Лого "Stellar Burgers" на главной странице