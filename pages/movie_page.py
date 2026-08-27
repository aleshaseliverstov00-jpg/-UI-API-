# pages/movie_page.py
# Карточка фильма

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from config import TIMEOUT


class MoviePage:
    def __init__(self, driver):
        self.driver = driver

        # Локаторы
        self.movie_title = (By.CSS_SELECTOR, ".movie_page_title")
        self.movie_year = (By.CSS_SELECTOR, ".movie_page_year")
        self.movie_rating = (By.CSS_SELECTOR, ".movie_page_rating .rating_value")
        self.movie_description = (By.CSS_SELECTOR, ".movie_page_description")

    def get_title(self) -> str:
        """Возвращает название фильма."""
        return WebDriverWait(self.driver, TIMEOUT).until(
            EC.presence_of_element_located(self.movie_title)
        ).text

    def get_year(self) -> str:
        """Возвращает год выпуска фильма."""
        return WebDriverWait(self.driver, TIMEOUT).until(
            EC.presence_of_element_located(self.movie_year)
        ).text

    def get_rating(self) -> str:
        """Возвращает рейтинг фильма."""
        return WebDriverWait(self.driver, TIMEOUT).until(
            EC.presence_of_element_located(self.movie_rating)
        ).text

    def get_description(self) -> str:
        """Возвращает описание фильма."""
        return WebDriverWait(self.driver, TIMEOUT).until(
            EC.presence_of_element_located(self.movie_description)
        ).text
        