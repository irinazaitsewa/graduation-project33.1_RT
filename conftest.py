from selenium import webdriver
from selenium.webdriver.common.by import By
import pytest


# Инициализация браузера
@pytest.fixture
def driver(request):
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.implicitly_wait(10)
    yield driver
    driver.quit()