import pytest
from selenium import webdriver
from pages.base import BasePage
from pages.locators import *
from pages.main import *


# TC-RT-014
def test_new_pass_page_open(driver):
    page = AuthPage(driver)
    page.forgot_password.click()
    print(f'TC-RT-014 \nУспешный переход на страницу восстановления пароля RT')
    assert page.get_relative_link() == '/auth/realms/b2c/login-actions/reset-credentials'


# TC-RT-018
def test_new_pass_tab_email(driver):
    page = NewPassPage(driver)
    page.tab_email.click()
    print(f"TC-RT-018 \nПереход на таб 'Почта' страницы восстановления пароля")
    assert page.tab_email.text == 'Почта'


# TC-RT-019
def test_new_pass_tab_phone(driver):
    page = NewPassPage(driver)
    page.tab_phone.click()
    print(f"TC-RT-019 \nПереход на таб 'Телефон' страницы восстановления пароля")
    assert page.tab_phone.text == 'Телефон'


# TC-RT-020
def test_new_pass_tab_login(driver):
    page = NewPassPage(driver)
    page.tab_login.click()
    print(f"TC-RT-020 \nПереход на таб 'Логин' страницы восстановления пароля")
    assert page.tab_login.text == 'Логин'


# TC-RT-021
def test_new_pass_tab_ls(driver):
    page = NewPassPage(driver)
    page.tab_ls.click()
    print(f"TC-RT-021 \nПереход на таб 'Лицевой счет' страницы восстановления пароля")
    assert page.tab_ls.text == 'Лицевой счёт'


# TC-RT-027
def test_reload_captcha(driver):
    page = NewPassPage(driver)
    first_captcha = driver.find_element(*NewPassLocators.NEW_PASS_IMAGE_CAPTCHA)
    page.btn_reload.click()
    new_captcha = driver.find_element(*NewPassLocators.NEW_PASS_IMAGE_CAPTCHA)
    print(f'TC-RT-027 \nКапча на странице восстановления пароля RT обновлена')
    assert new_captcha != first_captcha


# TC-RT-028
def test_come_back(driver):
    page = NewPassPage(driver)
    page.btn_come_back()
    print(f"TC-RT-028 \nНажали кнопку 'Вернуться к авторизации' со страницы восстановления пароля RT")
    assert page.get_relative_link() == '/auth/realms/b2c/login-actions/authenticate'
