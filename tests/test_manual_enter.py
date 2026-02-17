import pytest
from selenium import webdriver
from pages.base import BasePage
from pages.locators import *
from pages.main import *
from settings import *
import time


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