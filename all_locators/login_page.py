from selenium.webdriver.common.by import By

class LoginPageLocators:

    EMAIL_INPUT = (By.XPATH, ".//*[@id='root']/div/main/div/form/fieldset[1]/div/div/input") # Поле ввода "Email" в форме входа 
    PASSWORD_INPUT = (By.XPATH, ".//*[@id='root']/div/main/div/form/fieldset[2]/div/div/input") # Поле ввода "Пароль" в форме входа
    LOGIN_BUTTON = (By.XPATH, ".//*[@id='root']/div/main/div/form/button") # Кнопка "Войи" в форме входа
    REGISTER_BUTTON = (By.XPATH, ".//*[@id='root']/div/main/div/div/p[1]/a") # Кнопка "Зарегистрироваться" на странице входа
    RECOVER_PASSWORD_BUTTON = (By.XPATH, ".//*[@id='root']/div/main/div/div/p[2]/a") # Кнопка "Восстановить пароль" в форме регистрации