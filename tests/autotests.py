import pytest
from selenium import webdriver
from pages.base import BasePage
from pages.locators import *
from pages.main import *
from settings import *
import time


# TC-RT-001
def test_reg_page_open(driver):
    page = AuthPage(driver)
    page.enter_reg_page()
    print(f'TC-RT-001 \nУспешный переход на страницу регистрации RT')
    assert page.get_relative_link() == '/auth/realms/b2c/login-actions/registration'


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


# TC-RT-029
def test_new_pass_wrong_phone(driver):
    page = NewPassPage(driver)
    page.enter_username(invalid_phone)
    time.sleep(15)  #время на ручной ввод капчи
    page.btn_continue.click()

    error_mess = driver.find_element(*AuthLocators.AUTH_FORM_ERROR)
    assert error_mess.text == 'Неверный логин или текст с картинки'
    print(f'TC-RT-029 \nНегативный тест восстановления пароля по телефону: невалидный номер')


# TC-RT-030
def test_new_pass_wrong_email(driver):
    page = NewPassPage(driver)
    page.enter_username(invalid_email)
    time.sleep(15)  #время на ручной ввод капчи
    page.btn_continue.click()

    error_mess = driver.find_element(*AuthLocators.AUTH_FORM_ERROR)
    assert error_mess.text == 'Неверный логин или текст с картинки'
    print(f'TC-RT-030 \nНегативный тест восстановления пароля по электронной почте: невалидный email')


# TC-RT-031
def test_new_pass_wrong_login(driver):
    page = NewPassPage(driver)
    page.enter_username(invalid_login)
    time.sleep(15)  #время на ручной ввод капчи
    page.btn_continue.click()

    error_mess = driver.find_element(*AuthLocators.AUTH_FORM_ERROR)
    assert error_mess.text == 'Неверный логин или текст с картинки'
    print(f'TC-RT-031 \nНегативный тест восстановления пароля по логину: невалидный логин')


# TC-RT-032
def test_new_pass_wrong_ls(driver):
    page = NewPassPage(driver)
    page.tab_ls.click()
    page.enter_username(invalid_ls)
    time.sleep(15)  #время на ручной ввод капчи
    page.btn_continue.click()

    error_mess = driver.find_element(*AuthLocators.AUTH_FORM_ERROR)
    assert error_mess.text == 'Неверный логин или текст с картинки'
    print(f'TC-RT-032 \nНегативный тест восстановления пароля по лицевому счету: невалидный ЛС')


# TC-RT-033
def test_new_pass_wrong_captcha(driver):
    page = NewPassPage(driver)
    page.enter_username(valid_email)
    time.sleep(15)  #время на ручной ввод капчи (ввести символы, не совпадающие с изображением)
    page.btn_continue.click()

    error_mess = driver.find_element(*AuthLocators.AUTH_FORM_ERROR)
    assert error_mess.text == 'Неверный логин или текст с картинки'
    print(f'TC-RT-033 \nНегативный тест восстановления пароля: неверные символы капчи')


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