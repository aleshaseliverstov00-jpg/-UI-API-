# config.py
import os

UI_BASE_URL = "https://www.kinopoisk.ru"
API_BASE_URL = "https://api.kinopoisk.dev"

API_TOKEN = os.getenv("API_TOKEN", "9GFMVZ3-FQEMQQ8-QD8W1X6-R94W01S")

# Увеличиваем таймаут до 15 секунд
TIMEOUT = 15
LONG_TIMEOUT = 30