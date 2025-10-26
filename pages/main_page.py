import allure
from base_page import BasePage
from locators import ManeLocators, FeedLocators


class MainPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    def open_main_page(self):
        with allure.step(f'Перехд на оснвную страницу'):
            self.go_to_site("https://stellarburgers.education-services.ru/")

    def open_feed_page(self):
        with allure.step(f'Перехд на страницу ленты заказов'):
            self.go_to_site("https://stellarburgers.education-services.ru/feed")
    def lent_button_click(self):
        with allure.step("Нажимаем на кнопку 'Лента заказов'"):
            self.click(ManeLocators.lent_button)


    def constructor_button_click(self):
        with allure.step("Нажимаем на кнопку 'Конструктор'"):
            self.click(ManeLocators.constructor_button)
    def wait_for_main_page(self):
        with allure.step("Ожидаем загрузки главной страницы"):
            self.wait_for_element(ManeLocators.lent_button)
    def window_is_visible(self):
        with allure.step("Проверяем, что модальное окно открылось"):
            self.is_visible(ManeLocators.window)


    def close_window(self):

        with allure.step("Закрываем модальное окно"):
            self.click(ManeLocators.wx)

    def added_to_order(self, locator):
        with allure.step('Добавляем ингридиент'):
            self.drag_and_drop(locator, ManeLocators.order_place)
    def conform_order(self):
        with allure.step('Подтверждаем заказ'):
            self.click(ManeLocators.conform_order)
    def get_order_number(self):
        return self.get_text(ManeLocators.order_number)
    def get_orders_in_work(self):
        return self.get_text(FeedLocators.at_work_top)
    def get_today_count(self):
        return self.get_text(FeedLocators.score[1])
    def get_all_time_score(self):
        return self.get_text(FeedLocators.score[0])



