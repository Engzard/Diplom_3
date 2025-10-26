import allure
from selenium.webdriver import ActionChains
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.action = ActionChains(driver)

    def go_to_site(self, url):
        with allure.step(f'Переход на {url}'):
            self.driver.get(url)

    def wait_for_element(self, locator, timeout=10):
        with allure.step(f'Ожидание {locator}'):
            return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
            )

    def wait_for_clickable(self, locator, timeout=10):
        with allure.step(f'Ожидание {locator}'):
            return WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(locator)
        )
    def is_visible(self, locator, timeout=10):
        try:
            self.wait_for_element(locator, timeout)
            return True
        except:
            return False
    def click(self, locator):
        with allure.step(f'Клик {locator}'):
            self.wait_for_clickable(locator).click()

    def get_current_url(self):
        return self.driver.current_url

    def get_text(self, locator, timeout=10):
        element = self.wait_for_element(locator, timeout)
        return element.text

    def find_element(self, locator):
        return self.driver.find_element(*locator)

    def drag_and_drop(self, source_locator, target_locator):
        source = self.wait_for_element(source_locator)
        target = self.wait_for_element(target_locator)
        with allure.step(f'Перетаскивание элемента'):
            self.action.drag_and_drop(source, target).perform()



