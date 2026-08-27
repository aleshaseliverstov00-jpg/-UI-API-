# conftest.py
# Фикстуры для pytest

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
import requests
from config import API_TOKEN, API_BASE_URL


@pytest.fixture(scope="function")
def driver():
    """Фикстура для создания и закрытия драйвера Chrome."""
    options = Options()
    
    # Убираем безголовый режим (теперь браузер будет виден)
    # options.add_argument("--headless")  # ЗАКОММЕНТИРОВАНО!
    
    # Опции для стабильности
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option('useAutomationExtension', False)
    options.add_argument("--window-size=1920,1080")
    
    # Если хотите, чтобы браузер не закрывался сразу (для отладки), можно раскомментировать:
    # options.add_experimental_option("detach", True)

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    driver.implicitly_wait(5)  # Неявное ожидание
    yield driver
    driver.quit()


@pytest.fixture(scope="function")
def api_token():
    """Фикстура для API-токена."""
    return API_TOKEN


@pytest.fixture(scope="function")
def api_session():
    """Фикстура для сессии requests с авторизацией."""
    session = requests.Session()
    session.headers.update({
        "X-API-KEY": API_TOKEN,
        "Content-Type": "application/json"
    })
    return session
    