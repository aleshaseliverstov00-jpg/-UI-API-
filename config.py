# config.py
import os

# Базовые URL
UI_BASE_URL = "https://www.kinopoisk.ru"
API_BASE_URL = "https://api.kinopoisk.dev"

# API-токен (твой)
API_TOKEN = os.getenv("API_TOKEN", "9GFMVZ3-FQEMQQ8-QD8W1X6-R94W01S")

# Таймауты
TIMEOUT = 10
LONG_TIMEOUT = 30