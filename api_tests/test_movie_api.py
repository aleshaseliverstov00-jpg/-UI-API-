# api_tests/test_movie_api.py
# API-тесты для Кинопоиска

import pytest
import requests
import datetime
from config import API_BASE_URL


class TestMovieAPI:

    def test_get_movie_by_id_positive(self, api_session):
        """Тест-кейс 1: Получение фильма по ID (позитивный)."""
        response = api_session.get(f"{API_BASE_URL}/v1.4/movie/301")
        assert response.status_code == 200
        data = response.json()
        assert data.get("id") == 301
        assert "name" in data
        assert "year" in data
        assert "rating" in data

    def test_search_movies_by_query_positive(self, api_session):
        """Тест-кейс 2: Поиск фильмов по названию (позитивный)."""
        response = api_session.get(f"{API_BASE_URL}/v1.4/movie/search?query=Матрица")
        assert response.status_code == 200
        data = response.json()
        assert "docs" in data
        assert isinstance(data["docs"], list)
        found = any("Матрица" in movie.get("name", "") for movie in data["docs"])
        assert found, "Фильм 'Матрица' не найден в результатах"

    def test_get_premieres_positive(self, api_session):
        """Тест-кейс 3: Получение списка кинопремьер (позитивный)."""
        # Используем диапазон дат текущего месяца
        now = datetime.datetime.now()
        start_date = now.replace(day=1).strftime("%Y-%m-%d")
        if now.month == 12:
            end_date = now.replace(year=now.year + 1, month=1, day=1) - datetime.timedelta(days=1)
        else:
            end_date = now.replace(month=now.month + 1, day=1) - datetime.timedelta(days=1)
        end_date = end_date.strftime("%Y-%m-%d")
        
        response = api_session.get(
            f"{API_BASE_URL}/v1.4/movie",
            params={"premiere.russia": f"{start_date},{end_date}"}
        )
        assert response.status_code == 200, f"Ожидался 200, получен {response.status_code}"
        data = response.json()
        assert "docs" in data
        assert isinstance(data["docs"], list)

    def test_get_movie_without_token_negative(self):
        """Тест-кейс 4: Запрос без API-ключа (негативный)."""
        response = requests.get(f"{API_BASE_URL}/v1.4/movie/301")
        assert response.status_code == 401
        data = response.json()
        assert "message" in data

    def test_get_movie_invalid_id_negative(self, api_session):
        """Тест-кейс 5: Запрос с невалидным ID (негативный)."""
        response = api_session.get(f"{API_BASE_URL}/v1.4/movie/999999999")
        assert response.status_code in [400, 404]
        data = response.json()
        assert "message" in data
        