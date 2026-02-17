import pytest
from selenium import webdriver
from pages.base import BasePage
from pages.locators import *
from pages.main import *


# TC-RT-001
def test_reg_page_open(driver):
    page = AuthPage(driver)
    page.enter_reg_page()
    print(f'TC-RT-001 \nУспешный переход на страницу регистрации RT')
    assert page.get_relative_link() == '/auth/realms/b2c/login-actions/registration'

