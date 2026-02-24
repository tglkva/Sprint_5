from selenium.webdriver.common.by import By

class PersonalAccountPageLocators:

    CONSTRUCTOR_BUTTON = (By.XPATH, "//p[text()='Конструктор']") # Кнопка "Конструктор" на странице личного кабинета
    STELLAR_BURGERS_LOGO = (By.XPATH, ".//div[@class= 'AppHeader_header__logo__2D0X2']") # Логотип "Stellar Burgers" на странице личного кабинета
    EXIT_BUTTON = (By.XPATH, ".//button[text()= 'Выход']") # Кнопка "Выйти" на странице личного кабинета
 