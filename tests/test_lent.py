import pytest
import allure
from pages.main_page import MainPage
from locators import  IngredientLocators


class TestFeed:

    @allure.title("Проверка добавления заказа в раздел 'В работе'")
    @pytest.mark.parametrize("bun_locator,ingredient_locator", [
        (IngredientLocators.FLUORESCENT_BUN_R2D3, IngredientLocators.SPICY_X_SAUCE),
        (IngredientLocators.CRATOR_BUN_N200I, IngredientLocators.SPACE_SAUCE),
    ])
    def test_order_added_to_at_work(self, page, bun_locator, ingredient_locator):
        with allure.step("Добавляем ингредиенты в заказ"):
            page.added_to_order(bun_locator)
            page.added_to_order(ingredient_locator)

        with allure.step("Оформляем заказ"):
            page.conform_order()

        with allure.step("Получаем номер заказа"):
            order_number = page.get_order_number()

        with allure.step("Закрываем модальное окно"):
            page.close_window()

        with allure.step("Переходим в ленту заказов"):
            page.open_feed_page()

        with allure.step("Проверяем, что заказ отображается в разделе 'В работе'"):
            orders_in_work = page.get_orders_in_work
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
            today_count_text = feed_page.get_today_count
            initial_count = int(''.join(filter(str.isdigit, today_count_text)))

        with allure.step("Переходим в конструктор"):
            page.open()
        with allure.step('Cоздаем заказ'):
            page.added_to_order(bun_locator)
            page.added_to_order(ingredient_locator)
            page.conform_order()
            page.close_window()

        with allure.step("Возвращаемся в ленту и проверяем счетчик заказов за сегодня"):
            feed_page.open_feed_page()
            new_today_count_text = feed_page.get_today_count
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
            all_time_count_text = feed_page.get_all_time_score()
            initial_count = int(''.join(filter(str.isdigit, all_time_count_text)))

        with allure.step("Переходим в конструктор"):
            page.open()
        with allure.step('Cоздаем заказ'):
            page.added_to_order(bun_locator)
            page.added_to_order(ingredient_locator)
            page.conform_order()
            page.close_window()

        with allure.step("Возвращаемся в ленту и проверяем общий счетчик заказов"):
            feed_page.open_feed_page()
            new_all_time_count_text = feed_page.get_all_time_score()
            new_count = int(''.join(filter(str.isdigit, new_all_time_count_text)))

            assert new_count == initial_count + 1


