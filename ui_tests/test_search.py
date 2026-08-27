# ui_tests/test_search.py
# UI-тесты для поиска и карточки фильма

import pytest
from pages.main_page import MainPage
from pages.search_results_page import SearchResultsPage
from pages.movie_page import MoviePage


class TestSearch:
    def test_search_by_full_title(self, driver):
        """Тест-кейс 1: Поиск фильма по полному названию."""
        main_page = MainPage(driver)
        main_page.open()
        main_page.search_by_keyword("Матрица")

        results = SearchResultsPage(driver)
        first_title = results.get_first_movie_title()
        assert "Матрица" in first_title or "The Matrix" in first_title, \
            f"Фильм 'Матрица' не найден в результатах. Найдено: {first_title}"

    def test_search_by_partial_title(self, driver):
        """Тест-кейс 2: Поиск фильма по части названия."""
        main_page = MainPage(driver)
        main_page.open()
        main_page.search_by_keyword("Властелин")

        results = SearchResultsPage(driver)
        titles = results.get_all_movie_titles()
        # Проверяем, что хотя бы один фильм содержит слово "Властелин"
        found = any("Властелин" in title for title in titles)
        assert found, f"Ни один фильм не содержит 'Властелин'. Найдено: {titles[:3]}"

    def test_open_movie_card_from_search(self, driver):
        """Тест-кейс 3: Переход в карточку фильма из результатов поиска."""
        main_page = MainPage(driver)
        main_page.open()
        main_page.search_by_keyword("Матрица")

        results = SearchResultsPage(driver)
        results.click_first_movie()

        movie_page = MoviePage(driver)
        title = movie_page.get_title()
        assert title is not None and len(title) > 0, "Название фильма отсутствует на странице"

    def test_movie_card_info(self, driver):
        """Тест-кейс 4: Проверка информации в карточке фильма (на примере Интерстеллар)."""
        # Открываем сразу карточку фильма по ID (ссылка на фильм)
        driver.get("https://www.kinopoisk.ru/film/258687/")  # Интерстеллар

        movie_page = MoviePage(driver)
        year = movie_page.get_year()
        rating = movie_page.get_rating()
        description = movie_page.get_description()

        assert "2014" in year, f"Год не совпадает: {year}"
        assert rating is not None and rating != "", "Рейтинг отсутствует"
        assert description is not None and len(description) > 50, "Описание слишком короткое или отсутствует"

    def test_presence_of_premiere_section(self, driver):
        """Тест-кейс 5: Просмотр списка кинопремьер (проверка наличия раздела)."""
        driver.get("https://www.kinopoisk.ru/premiere/")
        # Проверяем, что на странице есть список фильмов
        movies = driver.find_elements(By.CSS_SELECTOR, ".premiere_items .item")
        assert len(movies) > 0, "Список премьер пуст или не загрузился"
        # Проверяем наличие названий у фильмов
        for movie in movies[:5]:
            title = movie.find_element(By.CSS_SELECTOR, ".name a").text
            assert title is not None and len(title) > 0, "Название фильма отсутствует"
            