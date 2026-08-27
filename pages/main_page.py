# pages/main_page.py
# Главная страница Кинопоиска

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from config import UI_BASE_URL, TIMEOUT


class MainPage:
    def __init__(self, driver):
        self.driver = driver
        self.url = UI_BASE_URL

        # Локаторы
        self.search_input = (By.NAME, "kp_query")
        self.search_button = (By.CLASS_NAME, "search-form__submit")
        self.search_suggest = (By.CLASS_NAME, "search-suggest")

    def open(self):
        """Открывает главную страницу."""
        self.driver.get(self.url)

    def search_by_keyword(self, keyword: str):
        """
        Выполняет поиск по ключевому слову.

        Args:
            keyword: str — ключевое слово для поиска.
        """
        # Найти поле поиска
        search_field = WebDriverWait(self.driver, TIMEOUT).until(
            EC.presence_of_element_located(self.search_input)
        )
        search_field.clear()
        search_field.send_keys(keyword)

        # Найти и нажать кнопку поиска
        search_btn = WebDriverWait(self.driver, TIMEOUT).until(
            EC.element_to_be_clickable(self.search_button)
        )
        search_btn.click()

        # Дождаться появления результатов (необязательно, но полезно)
        WebDriverWait(self.driver, TIMEOUT).until(
            EC.presence_of_element_located((By.CLASS_NAME, "search_results"))
        )
        