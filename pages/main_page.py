from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from config import UI_BASE_URL, TIMEOUT


class MainPage:
    def __init__(self, driver):
        self.driver = driver
        self.url = UI_BASE_URL

        # Актуальные локаторы (август 2026)
        self.search_input = (By.CSS_SELECTOR, "input[name='q']")
        self.search_button = (By.CSS_SELECTOR, "button[type='submit']")

    def open(self):
        self.driver.get(self.url)

    def search_by_keyword(self, keyword: str):
        search_field = WebDriverWait(self.driver, TIMEOUT).until(
            EC.presence_of_element_located(self.search_input)
        )
        search_field.clear()
        search_field.send_keys(keyword)

        search_btn = WebDriverWait(self.driver, TIMEOUT).until(
            EC.element_to_be_clickable(self.search_button)
        )
        search_btn.click()

        WebDriverWait(self.driver, TIMEOUT).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, ".search_results"))
        )

    def get_premiere_movies(self):
        self.driver.get(UI_BASE_URL + "/premiere/")
        return WebDriverWait(self.driver, TIMEOUT).until(
            EC.presence_of_all_elements_located((By.CSS_SELECTOR, ".premiere_items .item"))
        )
