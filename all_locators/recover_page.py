from selenium.webdriver.common.by import By

class RecoverPageLocators:

    EMAIL_INPUT = (By.XPATH, ".//*[@id='root']/div/main/div/form/fieldset/div/div") # Поле ввода "Email" на странице восстановления пароля
    RECOVER_BUTTON = (By.XPATH, ".//*[@id='root']/div/main/div/form/button") # Кнопка "Восстановить" в форме восстановления пароля
    PASS_INPUT = (By.XPATH, ".//*[@id='root']/div/main/div/form/fieldset[1]/div/div/input") # Поле ввода "Пароль" в форме восстановления пароля
    CODE_LETTER = (By.XPATH, ".//*[@id='root']/div/main/div/form/fieldset[2]/div/div/input") # Поле ввода "Введите код из письма" в форме восстановления пароля
    SAVE_BUTTON = (By.XPATH, ".//*[@id='root']/div/main/div/form/button") # Кнопка "Сохранить" в форме восстановления пароля
    LOGIN_BUTTON_RECOVER = (By.XPATH, "//*[@id='root']/div/main/div/div/p/a") # Кнопка "Войти" в форме восстановления пароля