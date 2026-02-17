from selenium.webdriver.common.by import By
from pages.base import BasePage
from pages.locators import *
from settings import base_url


class AuthPage(BasePage):
    """Класс реализует методы для работы с веб-элементами на странице авторизации"""
    def __init__(self, driver):
        super().__init__(driver)
        url = base_url
        driver.get(url)
        self.email = driver.find_element(*AuthLocators.AUTH_TAB_EMAIL)
        self.passw = driver.find_element(*AuthLocators.AUTH_FIELD_PASS)
        self.btn = driver.find_element(*AuthLocators.AUTH_BUTTON_ENTER)
        self.tab_email = driver.find_element(*AuthLocators.AUTH_TAB_EMAIL)
        self.tab_phone = driver.find_element(*AuthLocators.AUTH_TAB_PHONE)
        self.tab_login = driver.find_element(*AuthLocators.AUTH_TAB_LOGIN)
        self.tab_ls = driver.find_element(*AuthLocators.AUTH_TAB_LS)
        self.username = driver.find_element(*AuthLocators.AUTH_FIELD_USERNAME)
        self.password = driver.find_element(*AuthLocators.AUTH_FIELD_PASS)
        self.forgot_password = driver.find_element(*AuthLocators.AUTH_BUTTON_FORGOT_PASSWORD)
        self.btn = driver.find_element(*AuthLocators.AUTH_BUTTON_ENTER)
        self.reg_in = driver.find_element(*AuthLocators.AUTH_REG_IN)
        self.auth_by_vk = driver.find_element(*AuthLocators.AUTH_BY_VK)
        self.auth_by_ok = driver.find_element(*AuthLocators.AUTH_BY_OK)
        self.auth_by_mail = driver.find_element(*AuthLocators.AUTH_BY_MAIL)
        self.auth_by_tbank = driver.find_element(*AuthLocators.AUTH_BY_TBANK)
        self.auth_by_yandex = driver.find_element(*AuthLocators.AUTH_BY_YANDEX)


    def tab_email(self):
        """Авторизация через почту"""
        self.tab_email()


    def tab_phone(self):
        """Авторизация через мобильный телефон"""
        self.tab_phone()


    def tab_login(self):
        """Авторизация через логин"""
        self.tab_login()


    def tab_ls(self):
        """Авторизация через лицевой счет"""
        self.tab_ls()


    def enter_username(self, value):
        """Вводит email"""
        self.username.send_keys(value)


    def enter_password(self, value):
        """Вводит пароль"""
        self.password.send_keys(value)


    def forgot_password(self):
        """Кнопка 'Забыл пароль'"""
        self.forgot_password.click()


    def btn_click_enter(self):
        """Кнопка 'Войти'"""
        self.btn.click()


    def enter_reg_page(self):
        """Кнопка 'Зарегистрироваться'"""
        self.reg_in.click()


    def auth_by_vk(self):
        """Авторизация через 'ВКонтакте'"""
        self.auth_by_vk.click()


    def auth_by_ok(self):
        """Авторизация через 'Одноклассники'"""
        self.auth_by_ok()


    def auth_by_mail(self):
        """Авторизация через mail.ru"""
        self.auth_by_mail()


    def auth_by_tbank(self):
        """Авторизация через Т-банк"""
        self.auth_by_tbank()


    def auth_by_yandex(self):
        """Авторизация через Яндекс"""
        self.auth_by_yandex()


class NewPassPage(BasePage):
    """Класс реализует методы для работы с веб-элементами на странице восстановления пароля"""
    def __init__(self, driver):
        super().__init__(driver)
        url = 'https://b2c.passport.rt.ru/auth/realms/b2c/login-actions/reset-credentials'
        driver.get(url)
        self.tab_email = driver.find_element(*NewPassLocators.NEW_PASS_TAB_EMAIL)
        self.tab_phone = driver.find_element(*NewPassLocators.NEW_PASS_TAB_PHONE)
        self.tab_login = driver.find_element(*NewPassLocators.NEW_PASS_TAB_LOGIN)
        self.tab_ls = driver.find_element(*NewPassLocators.NEW_PASS_TAB_LS)
        self.username = driver.find_element(*NewPassLocators.NEW_PASS_FIELD_USERNAME)
        self.btn_continue = driver.find_element(*NewPassLocators.NEW_PASS_BUTTON_CONTINUE)
        self.btn_reload = driver.find_element(*NewPassLocators.NEW_PASS_RELOAD_CAPTCHA)
        self.come_back = driver.find_element(*NewPassLocators.NEW_PASS_BUTTON_BACK)


    def tab_email(self):
        """Восстановление пароля через почту"""
        self.tab_email()


    def tab_phone(self):
        """Восстановление пароля через мобильный телефон"""
        self.tab_phone()


    def tab_login(self):
        """Восстановление пароля через логин"""
        self.tab_login()


    def tab_ls(self):
        """Восстановление пароля через лицевой счет"""
        self.tab_ls()


    def enter_username(self, value):
        """Вводит email"""
        self.username.send_keys(value)


    def btn_continue(self):
        """Кнопка 'Продолжить'"""
        self.btn_continue.click()


    def btn_reload(self):
        """Кнопка обновления капчи"""
        self.btn_reload.click()


    def btn_come_back(self):
        """Кнопка 'Вернуться назад'"""
        self.come_back.click()