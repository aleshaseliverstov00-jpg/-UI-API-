from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from config import UI_BASE_URL, TIMEOUT


class MainPage:
    def __init__(self, driver):
        self.driver = driver
        self.url = UI_BASE_URL

    def open(self):
        self.driver.get(self.url)
        WebDriverWait(self.driver, TIMEOUT).until(
            EC.presence_of_element_located((By.TAG_NAME, "body"))
        )

    def search_by_keyword(self, keyword: str):
        search_field = WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located((By.NAME, "text"))
        )
        search_field.clear()
        search_field.send_keys(keyword)
        search_field.submit()

        WebDriverWait(self.driver, TIMEOUT).until(
            EC.url_contains("/search/")
        )
        WebDriverWait(self.driver, TIMEOUT).until(
            EC.presence_of_element_located((By.XPATH, "//a[contains(@href, '/film/')]"))
        )

    def get_premiere_movies(self):
        self.driver.get(UI_BASE_URL + "/premiere/")
        WebDriverWait(self.driver, TIMEOUT).until(
            EC.presence_of_element_located((By.XPATH, "//a[contains(@href, '/film/')]"))
        )
        return self.driver.find_elements(By.XPATH, "//a[contains(@href, '/film/')]")