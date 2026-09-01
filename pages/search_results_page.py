from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from config import TIMEOUT


class SearchResultsPage:
    def __init__(self, driver):
        self.driver = driver

    def get_first_movie_title(self) -> str:
        first_link = WebDriverWait(self.driver, TIMEOUT).until(
            EC.presence_of_element_located((By.XPATH, "(//a[contains(@href, '/film/')])[1]"))
        )
        return first_link.text

    def click_first_movie(self):
        first_link = WebDriverWait(self.driver, TIMEOUT).until(
            EC.element_to_be_clickable((By.XPATH, "(//a[contains(@href, '/film/')])[1]"))
        )
        first_link.click()
        WebDriverWait(self.driver, TIMEOUT).until(
            EC.url_contains("/film/")
        )

    def get_all_movie_titles(self) -> list:
        links = WebDriverWait(self.driver, TIMEOUT).until(
            EC.presence_of_all_elements_located((By.XPATH, "//a[contains(@href, '/film/')]"))
        )
        return [el.text for el in links[:10]]