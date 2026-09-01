# ui_tests/test_search.py
import pytest
from selenium.webdriver.common.by import By
from pages.main_page import MainPage
from pages.search_results_page import SearchResultsPage
from pages.movie_page import MoviePage


class TestSearch:

    def test_search_by_full_title(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        main_page.search_by_keyword("Матрица")

        results = SearchResultsPage(driver)
        first_title = results.get_first_movie_title()
        assert "Матрица" in first_title or "The Matrix" in first_title

    def test_search_by_partial_title(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        main_page.search_by_keyword("Властелин")

        results = SearchResultsPage(driver)
        titles = results.get_all_movie_titles()
        found = any("Властелин" in title for title in titles)
        assert found, f"Ни один фильм не содержит 'Властелин'. Найдено: {titles[:3]}"

    def test_open_movie_card_from_search(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        main_page.search_by_keyword("Матрица")

        results = SearchResultsPage(driver)
        results.click_first_movie()

        movie_page = MoviePage(driver)
        title = movie_page.get_title()
        assert title is not None and len(title) > 0

    def test_movie_card_info(self, driver):
        driver.get("https://www.kinopoisk.ru/film/258687/")  # Интерстеллар

        movie_page = MoviePage(driver)
        year = movie_page.get_year()
        rating = movie_page.get_rating()
        description = movie_page.get_description()

        assert "2014" in year, f"Год не совпадает: {year}"
        assert rating is not None and rating != "", "Рейтинг отсутствует"
        assert description is not None and len(description) > 50, "Описание слишком короткое"

    def test_presence_of_premiere_section(self, driver):
        main_page = MainPage(driver)
        movies = main_page.get_premiere_movies()
        assert len(movies) > 0, "Список премьер пуст или не загрузился"
        for movie in movies[:5]:
            title = movie.find_element(By.CSS_SELECTOR, ".name a").text
            assert title is not None and len(title) > 0, "Название фильма отсутствует"
