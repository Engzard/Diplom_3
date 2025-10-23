import pytest
from selenium import webdriver
from test_main import MainPage

@pytest.fixture(scope="class")
def driver():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()

@pytest.fixture(scope="class")
def page(driver):
    page = MainPage(driver)
    page.open()
    return page