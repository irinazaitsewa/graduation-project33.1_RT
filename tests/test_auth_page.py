import pytest
from selenium import webdriver
from pages.base import BasePage
from pages.locators import *
from pages.main import *
from settings import *


# TC-RT-034
def test_auth_page_open(driver):
    page = AuthPage(driver)
    print(f'TC-RT-034 \nУспешный переход на страницу авторизации RT')
    assert page.get_relative_link() == '/auth/realms/b2c/protocol/openid-connect/auth'


# TC-RT-039
def test_auth_tab_email(driver):
    page = AuthPage(driver)
    page.tab_email.click()
    print(f"TC-RT-039 \nПереход на таб 'Почта' страницы авторизации")
    assert page.tab_email.text == 'Почта'


# TC-RT-040
def test_auth_tab_phone(driver):
    page = AuthPage(driver)
    page.tab_phone.click()
    print(f"TC-RT-040 \nПереход на таб 'Телефон' страницы авторизации")
    assert page.tab_phone.text == 'Телефон'


# TC-RT-041
def test_auth_tab_login(driver):
    page = AuthPage(driver)
    page.tab_login.click()
    print(f"TC-RT-041 \nПереход на таб 'Логин' страницы авторизации")
    assert page.tab_login.text == 'Логин'


# TC-RT-042
def test_auth_tab_ls(driver):
    page = AuthPage(driver)
    page.tab_ls.click()
    print(f"TC-RT-042 \nПереход на таб 'Лицевой счет' страницы авторизации")
    assert page.tab_ls.text == 'Лицевой счёт'


# TC-RT-043
def test_auth_email(driver):
    page = AuthPage(driver)
    page.tab_email.click()
    page.enter_username(valid_email)
    page.enter_password(valid_password)
    page.btn_click_enter()
    print(f'TC-RT-043 \nУспешная авторизация в личном кабинете RT с валидными данными')
    assert page.get_relative_link() == '/account_b2c/page'


# TC-RT-047
def test_auth_page_invalid_email(driver):
    page = AuthPage(driver)
    page.enter_username(invalid_email)
    page.enter_password(valid_password)
    page.btn_click_enter()

    error_mess = driver.find_element(*AuthLocators.AUTH_FORM_ERROR)
    assert error_mess.text == 'Неверный логин или пароль'
    print(f'TC-RT-047 \nНегативный тест авторизации: невалидный email')


# TC-RT-048
def test_auth_page_invalid_password(driver):
    page = AuthPage(driver)
    page.enter_username(valid_email)
    page.enter_password(invalid_password)
    page.btn_click_enter()

    error_mess = driver.find_element(*AuthLocators.AUTH_FORM_ERROR)
    assert error_mess.text == 'Неверный логин или пароль'
    print(f'TC-RT-048 \nНегативный тест авторизации: невалидный пароль')


# TC-RT-049
def test_auth_by_tbank(driver):
    page = AuthPage(driver)
    page.auth_by_tbank.click()
    print(f'TC-RT-049 \nАвторизация через Т-банк')
    assert page.get_relative_link() == '/auth/step'


# TC-RT-050
def test_auth_by_yandex(driver):
    page = AuthPage(driver)
    page.auth_by_yandex.click()
    print(f'TC-RT-050 \nАвторизация через сервис Яндекс')
    assert page.get_relative_link() == '/pwl-yandex/auth/add'


# TC-RT-051
def test_auth_by_vk(driver):
    page = AuthPage(driver)
    page.auth_by_vk.click()
    print(f'TC-RT-051 \nАвторизация через соцсеть ВК')
    assert page.get_relative_link() == '/auth'


# TC-RT-052
def test_auth_by_mail(driver):
    page = AuthPage(driver)
    page.auth_by_mail.click()
    print(f'TC-RT-052 \nАвторизация через портал mail.ru')
    assert page.get_relative_link() == '/oauth/authorize'


# TC-RT-053
def test_auth_by_ok(driver):
    page = AuthPage(driver)
    page.auth_by_ok.click()
    print(f'TC-RT-053 \nАвторизация через соцсеть Одноклассники')
    assert page.get_relative_link() == '/dk'