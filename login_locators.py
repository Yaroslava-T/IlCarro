from selenium.webdriver.common.by import By

LOGIN_LINK = (By.XPATH, "(//a[@href='/login'])[1]")                 # Ссылка Log in в верхнем меню
EMAIL_INPUT = (By.NAME, "username")                                # Поле Email
PASSWORD_INPUT = (By.NAME, "password")                             # Поле Password
LOGIN_BUTTON = (By.XPATH, "//button[normalize-space()='Y’alla!']")  # Кнопка входа Y’alla!
OK_BUTTON = (By.XPATH, "//*[text()='OK']")                         # Кнопка OK в окне подтверждения