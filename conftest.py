# conftest.py
import pytest
from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.firefox.service import Service
from webdriver_manager.firefox import GeckoDriverManager
import requests
from config import API_TOKEN, API_BASE_URL


@pytest.fixture(scope="function")
def driver():
    """
    Фикстура для создания и закрытия драйвера Firefox.
    GeckoDriverManager автоматически скачает нужную версию драйвера.
    """
    options = Options()
    # Опции для стабильности
    options.add_argument("--width=1920")
    options.add_argument("--height=1080")
    # Если нужен безголовый режим, раскомментируй:
    # options.add_argument("--headless")
    options.set_preference("browser.download.folderList", 2)
    options.set_preference("browser.download.manager.showWhenStarting", False)

    service = Service(GeckoDriverManager().install())
    driver = webdriver.Firefox(service=service, options=options)
    driver.implicitly_wait(5)
    yield driver
    driver.quit()


@pytest.fixture(scope="function")
def api_token():
    return API_TOKEN


@pytest.fixture(scope="function")
def api_session():
    session = requests.Session()
    session.headers.update({
        "X-API-KEY": API_TOKEN,
        "Content-Type": "application/json"
    })
    return session