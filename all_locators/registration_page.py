from selenium.webdriver.common.by import By

class RegistrationPageLocators:

    NAME_INPUT = (By.XPATH, ".//*[@id='root']/div/main/div/form/fieldset[1]/div/div/input") # Поле ввода "Имя" в форме регистрации
    EMAIL_INPUT = (By.XPATH, ".//*[@id='root']/div/main/div/form/fieldset[2]/div/div/input") # Поле ввода "Email" в форме регистрации
    PASSWORD_INPUT = (By.XPATH, ".//input[@name='Пароль']") # Поле ввода "Пароль" в форме регистрации
    REGISTER_BUTTON = (By.XPATH, ".//button[text()='Зарегистрироваться']") # Кнопка "Зарегистрироваться" в форме регистрации
    LOGIN_BUTTON_REGISTRATION = (By.XPATH, ".//*[@id='root']/div/main/div/div/p/a") # Кнопка "Войти" в форме регистрации
    ERROR_MESSAGE = (By.XPATH, "//*[@id='root']/div/main/div/form/fieldset[3]/div/p")