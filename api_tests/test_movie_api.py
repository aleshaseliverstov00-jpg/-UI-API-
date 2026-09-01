# api_tests/test_movie_api.py
import pytest
import requests
import datetime
from config import API_BASE_URL


class TestMovieAPI:

    def test_get_movie_by_id_positive(self, api_session):
        response = api_session.get(f"{API_BASE_URL}/v1.4/movie/301")
        assert response.status_code == 200
        data = response.json()
        assert data.get("id") == 301
        assert "name" in data
        assert "year" in data
        assert "rating" in data

    def test_search_movies_by_query_positive(self, api_session):
        response = api_session.get(f"{API_BASE_URL}/v1.4/movie/search?query=Матрица")
        assert response.status_code == 200
        data = response.json()
        assert "docs" in data
        assert isinstance(data["docs"], list)
        found = any("Матрица" in movie.get("name", "") for movie in data["docs"])
        assert found, "Фильм 'Матрица' не найден в результатах"

    def test_get_premieres_positive(self, api_session):
        """
        Тест-кейс 3: Получение списка кинопремьер (позитивный).
        Используем эндпоинт /v1.4/movie/premieres, если работает,
        иначе пробуем параметр month или premiere.russia.
        """
        now = datetime.datetime.now()
        month_str = now.strftime("%Y-%m")

        # Попытка 1: эндпоинт /premieres
        response = api_session.get(f"{API_BASE_URL}/v1.4/movie/premieres")
        if response.status_code == 200:
            data = response.json()
            assert "docs" in data
            assert isinstance(data["docs"], list)
            return

        # Попытка 2: параметр month
        response = api_session.get(
            f"{API_BASE_URL}/v1.4/movie",
            params={"month": month_str}
        )
        if response.status_code == 200:
            data = response.json()
            assert "docs" in data
            assert isinstance(data["docs"], list)
            return

        # Попытка 3: параметр premiere.russia с одной датой (первое число следующего месяца)
        if now.month == 12:
            next_month = now.replace(year=now.year + 1, month=1, day=1)
        else:
            next_month = now.replace(month=now.month + 1, day=1)
        date_str = next_month.strftime("%Y-%m-%d")
        response = api_session.get(
            f"{API_BASE_URL}/v1.4/movie",
            params={"premiere.russia": date_str}
        )
        if response.status_code == 200:
            data = response.json()
            assert "docs" in data
            assert isinstance(data["docs"], list)
            return

        # Если ничего не сработало — падаем с сообщением
        assert False, f"Не удалось получить премьеры. Последний статус: {response.status_code}, ответ: {response.text[:200]}"

    def test_get_movie_without_token_negative(self):
        response = requests.get(f"{API_BASE_URL}/v1.4/movie/301")
        assert response.status_code == 401
        data = response.json()
        assert "message" in data

    def test_get_movie_invalid_id_negative(self, api_session):
        response = api_session.get(f"{API_BASE_URL}/v1.4/movie/999999999")
        assert response.status_code in [400, 404]
        data = response.json()
        assert "message" in data
