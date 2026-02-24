from selenium.webdriver.common.by import By

class ConstructorLocators:

    BUNS_BUTTON = (By.XPATH, ".//div//span[text() = 'Булки']") # Кнопка "Булки" на странице конструктора бургеров
    SAUCES_BUTTON = (By.XPATH, ".//div//span[text() = 'Соусы']") # Кнопка "Соусы" на странице конструктора бургеров
    FILLINGS_BUTTON = (By.XPATH, ".//div//span[text() = 'Начинки']") # Кнопка "Начинки" на странице конструктора бургеров
    BUNS_TEXT = (By.XPATH, ".//div//h2[text() = 'Булки']") # Разделение меню тестом "Булочки"
    SAUCES_TEXT = (By.XPATH, ".//div//h2[text() = 'Соусы']") # Разделение меню тестом "Соусы"
    FILLINGS_TEXT = (By.XPATH, ".//div//h2[text() = 'Начинки']") # Разделение меню тестом "Начинки"