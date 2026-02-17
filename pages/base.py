from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from urllib.parse import urlparse
from settings import base_url
from pages.locators import MainPageLocators


class BasePage:
    """Методы для работы с webdriver"""
    def __init__(self, driver):
        self.driver = driver
        self.base_url = base_url


    def go_to_site(self):
        """Страница открыта в браузере"""
        return self.driver.get(self.base_url)


    def find_element(self, locator):
        """Находит и возвращает элемент"""
        return WebDriverWait(self.driver, 5).until(EC.presence_of_element_located(locator), message=f'Не найден {locator}')


    def find_many_elements(self, locator, time=10):
        """Находит и возвращает список элементов"""
        return WebDriverWait(self.driver, time).until(EC.presence_of_all_elements_located(locator),message=f'Не найден {locator}')


    def should_be_menu_autorization(self):
        menu_autorization = self.find_element(*MainPageLocators.PAGE_AUTH)
        result = menu_autorization.text
        assert result =='Авторизация'


    def get_relative_link(self):
        """Адрес текущей страницы"""
        url = urlparse(self.driver.current_url)
        return url.path


    def find_element_until_to_be_clickable(self, locator, time=10):
        """Ищет элемент в течение 10сек., пока он не станет кликабельным"""
        return WebDriverWait(self.driver, time).until(EC.element_to_be_clickable(locator), message=f'Элемент не кликабелен {locator}')



