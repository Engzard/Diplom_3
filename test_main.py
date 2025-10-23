import pytest
import allure
from selenium.webdriver import ActionChains
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from locators import ManeLocators, IngredientLocators, FeedLocators


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.action = ActionChains(driver)

    def go_to_site(self, url):
        self.driver.get(url)

    def wait_for_element(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )

    def wait_for_clickable(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(locator)
        )

    def click(self, locator):
        self.wait_for_clickable(locator).click()

    def send_keys(self, locator, text):
        self.wait_for_element(locator).send_keys(text)

    def clear_and_send_keys(self, locator, text):
        element = self.wait_for_element(locator)
        element.clear()
        element.send_keys(text)

    def get_current_url(self):
        return self.driver.current_url

    def wait_for_url_contains(self, text, timeout=10):
        WebDriverWait(self.driver, timeout).until(
            EC.url_contains(text))

    def get_text(self, locator, timeout=10):
        element = self.wait_for_element(locator, timeout)
        return element.text

    def is_visible(self, locator, timeout=10):
        try:
            self.wait_for_element(locator, timeout)
            return True
        except:
            return False

    def find_element(self, locator):
        return self.driver.find_element(*locator)

    def drag_and_drop(self, source_locator, target_locator):
        source = self.wait_for_element(source_locator)
        target = self.wait_for_element(target_locator)
        self.action.drag_and_drop(source, target).perform()


class MainPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    def open(self):
        self.go_to_site("https://stellarburgers.education-services.ru/")

    def open_feed_page(self):
        self.go_to_site("https://stellarburgers.education-services.ru/feed")


class TestStellarBurgers:

    @allure.title("Проверка перехода на страницу ленты заказов по кнопке 'Лента заказов'")
    def test_lent_button_redirects_to_feed_page(self, page):
        with allure.step("Нажимаем на кнопку 'Лента заказов'"):
            page.click(ManeLocators.lent_button)

        with allure.step("Ожидаем загрузки страницы feed"):
            page.wait_for_element(FeedLocators.ORDER_FEED_SECTION)

        with allure.step("Проверяем, что текущий URL соответствует странице ленты заказов"):
            assert page.get_current_url() == "https://stellarburgers.education-services.ru/feed"

    @allure.title("Проверка перехода на главную страницу по кнопке 'Конструктор'")
    def test_constructor_button_redirects_to_main_page(self, page):
        with allure.step("Переходим на страницу ленты"):
            page.open_feed_page()

        with allure.step("Нажимаем на кнопку 'Конструктор'"):
            page.click(ManeLocators.constructor_button)

        with allure.step("Ожидаем загрузки главной страницы"):
            page.wait_for_element(ManeLocators.lent_button)

        with allure.step("Проверяем, что текущий URL соответствует главной странице"):
            assert page.get_current_url() == "https://stellarburgers.education-services.ru/"

    @allure.title("Проверка открытия модального окна при клике на ингредиент: {ingredient_locator}")
    @pytest.mark.parametrize("ingredient_locator", [
        IngredientLocators.FLUORESCENT_BUN_R2D3,
        IngredientLocators.CRATOR_BUN_N200I,
        IngredientLocators.SPICY_X_SAUCE,
        IngredientLocators.SPACE_SAUCE,
        IngredientLocators.GALACTIC_SAUCE,
        IngredientLocators.ANATARIAN_SAUCE,
        IngredientLocators.PROTOSOMIA_MEAT,
        IngredientLocators.BEEF_METEORITE,
        IngredientLocators.MAGNOLIA_BIOPATTY,
        IngredientLocators.TETRAODONTIMFORM_FILLET,
        IngredientLocators.MINERAL_RINGS,
        IngredientLocators.FALLENIAN_FRUITS,
        IngredientLocators.MARTIAN_CRYSTALS,
        IngredientLocators.EXO_PLANTAGO_SALAD
    ])
    def test_ingredient_click_opens_modal_window(self, page, ingredient_locator):
        with allure.step("Кликаем на ингредиент"):
            page.click(ingredient_locator)

        with allure.step("Проверяем, что модальное окно открылось"):
            assert page.is_visible(ManeLocators.window)

        with allure.step("Закрываем модальное окно"):
            page.click(ManeLocators.wx)

        with allure.step("Проверяем, что модальное окно закрылось"):
            assert not page.is_visible(ManeLocators.window, timeout=5)

    @allure.title("Проверка добавления заказа в раздел 'В работе'")
    @pytest.mark.parametrize("bun_locator,ingredient_locator", [
        (IngredientLocators.FLUORESCENT_BUN_R2D3, IngredientLocators.SPICY_X_SAUCE),
        (IngredientLocators.CRATOR_BUN_N200I, IngredientLocators.SPACE_SAUCE),
    ])
    def test_order_added_to_at_work(self, page, bun_locator, ingredient_locator):
        with allure.step("Добавляем ингредиенты в заказ"):
            page.drag_and_drop(bun_locator, ManeLocators.order_place)
            page.drag_and_drop(ingredient_locator, ManeLocators.order_place)

        with allure.step("Оформляем заказ"):
            page.click(ManeLocators.conform_order)

        with allure.step("Получаем номер заказа"):
            order_number = page.get_text(ManeLocators.order_number)

        with allure.step("Закрываем модальное окно"):
            page.click(ManeLocators.owx)

        with allure.step("Переходим в ленту заказов"):
            page.click(ManeLocators.lent_button)

        with allure.step("Проверяем, что заказ отображается в разделе 'В работе'"):
            orders_in_work = page.get_text(FeedLocators.at_work_top)
            assert order_number in orders_in_work

    @allure.title("Проверка увеличения счетчика заказов за сегодня")
    @pytest.mark.parametrize("bun_locator,ingredient_locator", [
        (IngredientLocators.FLUORESCENT_BUN_R2D3, IngredientLocators.SPICY_X_SAUCE),
        (IngredientLocators.CRATOR_BUN_N200I, IngredientLocators.SPACE_SAUCE),
    ])
    def test_today_order_counter_increases(self, driver, page, bun_locator, ingredient_locator):
        with allure.step("Создаем новую страницу для работы с лентой"):
            feed_page = MainPage(driver)

        with allure.step("Переходим на страницу ленты заказов"):
            feed_page.open_feed_page()

        with allure.step("Получаем текущее количество заказов за сегодня"):
            today_count_text = feed_page.get_text(FeedLocators.today_score)
            initial_count = int(''.join(filter(str.isdigit, today_count_text)))

        with allure.step("Переходим в конструктор и создаем заказ"):
            page.open()
            page.drag_and_drop(bun_locator, ManeLocators.order_place)
            page.drag_and_drop(ingredient_locator, ManeLocators.order_place)
            page.click(ManeLocators.conform_order)
            page.wait_for_element(ManeLocators.order_number)
            page.click(ManeLocators.owx)

        with allure.step("Возвращаемся в ленту и проверяем счетчик заказов за сегодня"):
            feed_page.open_feed_page()
            new_today_count_text = feed_page.get_text(FeedLocators.today_score)
            new_count = int(''.join(filter(str.isdigit, new_today_count_text)))

            assert new_count == initial_count + 1

    @allure.title("Проверка увеличения общего счетчика заказов за все время")
    @pytest.mark.parametrize("bun_locator,ingredient_locator", [
        (IngredientLocators.FLUORESCENT_BUN_R2D3, IngredientLocators.SPICY_X_SAUCE),
        (IngredientLocators.CRATOR_BUN_N200I, IngredientLocators.SPACE_SAUCE),
    ])
    def test_all_time_order_counter_increases(self, driver, page, bun_locator, ingredient_locator):
        with allure.step("Создаем новую страницу для работы с лентой"):
            feed_page = MainPage(driver)

        with allure.step("Переходим на страницу ленты заказов"):
            feed_page.open_feed_page()

        with allure.step("Получаем текущее общее количество заказов"):
            all_time_count_text = feed_page.get_text(FeedLocators.all_time_score)
            initial_count = int(''.join(filter(str.isdigit, all_time_count_text)))

        with allure.step("Переходим в конструктор и создаем заказ"):
            page.open()
            page.drag_and_drop(bun_locator, ManeLocators.order_place)
            page.drag_and_drop(ingredient_locator, ManeLocators.order_place)
            page.click(ManeLocators.conform_order)
            page.wait_for_element(ManeLocators.order_number)
            page.click(ManeLocators.owx)

        with allure.step("Возвращаемся в ленту и проверяем общий счетчик заказов"):
            feed_page.open_feed_page()
            new_all_time_count_text = feed_page.get_text(FeedLocators.all_time_score)
            new_count = int(''.join(filter(str.isdigit, new_all_time_count_text)))

            assert new_count == initial_count + 1
