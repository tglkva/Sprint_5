from selenium.webdriver.common.by import By

class RegistrationPageLocators:

    NAME_INPUT = (By.XPATH, ".//label[text()='Имя']/following-sibling::input[1]") # Поле ввода "Имя" в форме регистрации
    EMAIL_INPUT = (By.XPATH, ".//label[text()='Email']/following-sibling::input") # Поле ввода "Email" в форме регистрации
    PASSWORD_INPUT = (By.XPATH, ".//label[text()='Пароль']/following-sibling::input") # Поле ввода "Пароль" в форме регистрации
    REGISTER_BUTTON = (By.XPATH, ".//button[text()='Зарегистрироваться']") # Кнопка "Зарегистрироваться" в форме регистрации
    LOGIN_BUTTON_REGISTRATION = (By.XPATH, ".//a[text()='Войти']") # Кнопка "Войти" в форме регистрации
    ERROR_MESSAGE = (By.XPATH, ".//p[text()='Некорректный пароль']") # Сообщение "Некорректный пароль" при невалидном пароле

