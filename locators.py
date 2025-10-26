from selenium.webdriver.common.by import By
class ManeLocators:
    constructor_button = (By.CLASS_NAME, "AppHeader_header__linkText__3q_va ml-2")
    lent_button = (By.CLASS_NAME, "AppHeader_header__linkText__3q_va ml-2")
    window = (By.CLASS_NAME, "Modal_modal__contentBox__sCy8X pt-10 pb-15")
    conform_order = (By.XPATH, "//button[text()='Оформить заказ']")
    wx = (By.CSS_SELECTOR, 'fill-rule="evenodd"')
    order_number = (By.CLASS_NAME, "Modal_modal__title_shadow__3ikwq Modal_modal__title__2L34m text text_type_digits-large mb-8")
    order_place = (By.CLASS_NAME, "constructor-element__text")
class FeedLocators:
    score = (By.CLASS_NAME, "OrderFeed_number__2MbrQ text text_type_digits-large")
    at_work_top = lent_button = (By.CLASS_NAME, "text text_type_digits-default mb-2")

class IngredientLocators:
    FLUORESCENT_BUN_R2D3 = (By.CSS_SELECTOR, 'img[alt="Флюоресцентная булка R2-D3"]')
    CRATOR_BUN_N200I = (By.CSS_SELECTOR, 'img[alt="Краторная булка N-200i"]')
    SPICY_X_SAUCE = (By.CSS_SELECTOR, 'img[alt="Соус Spicy-X"]')
    SPACE_SAUCE = (By.CSS_SELECTOR, 'img[alt="Соус фирменный Space Sauce"]')
    GALACTIC_SAUCE = (By.CSS_SELECTOR, 'img[alt="Соус традиционный галактический"]')
    ANATARIAN_SAUCE = (By.CSS_SELECTOR, 'img[alt="Соус с шипами Антарианского плоскоходца"]')
    PROTOSOMIA_MEAT = (By.CSS_SELECTOR, 'img[alt="Мясо бессмертных моллюсков Protostomia"]')
    BEEF_METEORITE = (By.CSS_SELECTOR, 'img[alt="Говяжий метеорит (отбивная)"]')
    MAGNOLIA_BIOPATTY = (By.CSS_SELECTOR, 'img[alt="Биокотлета из марсианской Магнолии"]')
    TETRAODONTIMFORM_FILLET = (By.CSS_SELECTOR, 'img[alt="Филе Люминесцентного тетраодонтимформа"]')
    MINERAL_RINGS = (By.CSS_SELECTOR, 'img[alt="Хрустящие минеральные кольца"]')
    FALLENIAN_FRUITS = (By.CSS_SELECTOR, 'img[alt="Плоды Фалленианского дерева"]')
    MARTIAN_CRYSTALS = (By.CSS_SELECTOR, 'img[alt="Кристаллы марсианских альфа-сахаридов"]')
    EXO_PLANTAGO_SALAD = (By.CSS_SELECTOR, 'img[alt="Мини-салат Экзо-Плантаго"]')
