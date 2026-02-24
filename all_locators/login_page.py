from selenium.webdriver.common.by import By

class LoginPageLocators:

    EMAIL_INPUT = (By.XPATH, ".//input[@name = 'name']") # Поле ввода "Email" в форме входа 
    PASSWORD_INPUT = (By.XPATH, ".//input[@name = 'Пароль']") # Поле ввода "Пароль" в форме входа
    LOGIN_BUTTON = (By.XPATH, ".//a[text() = 'Зарегистрироваться']") # Кнопка "Войи" в форме входа
    REGISTER_BUTTON = (By.XPATH, ".//*[@id='root']/div/main/div/div/p[1]/a") # Кнопка "Зарегистрироваться" на странице входа
    RECOVER_PASSWORD_BUTTON = (By.XPATH, ".//a[text() = 'Восстановить пароль']") # Кнопка "Восстановить пароль" в форме регистрации