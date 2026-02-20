from selenium.webdriver.common.by import By

class PersonalAccountPageLocators:

    CONSTRUCTOR_BUTTON = (By.XPATH, "//p[text()='Конструктор']") # Кнопка "Конструктор" на странице личного кабинета
    STELLAR_BURGERS_LOGO = (By.XPATH, ".//*[@id='root']/div/header/nav/div/a/svg") # Логотип "Stellar Burgers" на странице личного кабинета
    EXIT_BUTTON = (By.XPATH, ".//*[@id='root']/div/main/div/nav/ul/li[3]/button") # Кнопка "Выйти" на странице личного кабинета
 