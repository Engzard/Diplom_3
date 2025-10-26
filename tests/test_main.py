import pytest
import allure
from locators import IngredientLocators
from pages.main_page import MainPage


class TestStellarBurgers(MainPage):

    @allure.title("Проверка перехода на страницу ленты заказов по кнопке 'Лента заказов'")
    def test_lent_button_redirects_to_feed_page(self, page):
        page.lent_button_click()
        page.feed_page_wait()

        with allure.step("Проверяем, что текущий URL соответствует странице ленты заказов"):
            assert page.get_current_url() == "https://stellarburgers.education-services.ru/feed"

    @allure.title("Проверка перехода на главную страницу по кнопке 'Конструктор'")
    def test_constructor_button_redirects_to_main_page(self, page):
        with allure.step("Переходим на страницу ленты"):
            page.open_feed_page()
        page.constructor_button_click()
        with allure.step("Ожидаем загрузки главной страницы"):
            page.wait_for_main_page()
        with allure.step("Проверяем, что текущий URL соответствует главной странице"):
            assert page.get_current_url() == "https://stellarburgers.education-services.ru/"

    @allure.title("Проверка открытия модального окна при клике на ингредиент")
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
            assert page.window_is_visible

        with allure.step("Закрываем модальное окно"):
            page.close_window()

        with allure.step("Проверяем, что модальное окно закрылось"):
            assert not page.window_is_visible

