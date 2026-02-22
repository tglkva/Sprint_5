from selenium.webdriver.common.by import By

class ConstructorLocators:

    BUNS_BUTTON = (By.XPATH, ".//*[@id='root']/div/main/section[1]/div[1]/div[1]/span") # Кнопка "Булки" на странице конструктора бургеров
    SAUCES_BUTTON = (By.XPATH, ".//*[@id='root']/div/main/section[1]/div[1]/div[2]/span") # Кнопка "Соусы" на странице конструктора бургеров
    FILLINGS_BUTTON = (By.XPATH, ".//*[@id='root']/div/main/section[1]/div[1]/div[3]/span") # Кнопка "Начинки" на странице конструктора бургеров
    BUNS_TEXT = (By.XPATH, "//*[@id='root']/div/main/section[1]/div[2]/h2[1]") # Разделение меню тестом "Булочки"
    SAUCES_TEXT = (By.XPATH, "//*[@id='root']/div/main/section[1]/div[2]/h2[2]") # Разделение меню тестом "Соусы"
    FILLINGS_TEXT = (By.XPATH, "//*[@id='root']/div/main/section[1]/div[2]/h2[3]") # Разделение меню тестом "Начинки"