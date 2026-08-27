# pages/search_results_page.py
# Страница результатов поиска

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from config import TIMEOUT


class SearchResultsPage:
    def __init__(self, driver):
        self.driver = driver

        # Локаторы
        self.first_movie_card = (By.CSS_SELECTOR, ".search_results .item:first-child .info a")
        self.movie_titles = (By.CSS_SELECTOR, ".search_results .item .info a")

    def get_first_movie_title(self) -> str:
        """Возвращает текст первого фильма в результатах."""
        first_movie = WebDriverWait(self.driver, TIMEOUT).until(
            EC.presence_of_element_located(self.first_movie_card)
        )
        return first_movie.text

    def click_first_movie(self):
        """Кликает по первому фильму в результатах."""
        first_movie = WebDriverWait(self.driver, TIMEOUT).until(
            EC.element_to_be_clickable(self.first_movie_card)
        )
        first_movie.click()

    def get_all_movie_titles(self) -> list:
        """Возвращает список названий всех фильмов в результатах."""
        titles = WebDriverWait(self.driver, TIMEOUT).until(
            EC.presence_of_all_elements_located(self.movie_titles)
        )
        return [el.text for el in titles]
        