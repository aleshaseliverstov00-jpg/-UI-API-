from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from config import TIMEOUT


class MoviePage:
    def __init__(self, driver):
        self.driver = driver

    def get_title(self) -> str:
        return WebDriverWait(self.driver, TIMEOUT).until(
            EC.presence_of_element_located((By.TAG_NAME, "h1"))
        ).text

    def get_year(self) -> str:
        year_elem = WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located((By.XPATH, "//*[contains(text(), '2014')]"))
        )
        return year_elem.text

    def get_rating(self) -> str:
        try:
            rating_elem = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.XPATH, "//*[@itemprop='ratingValue']"))
            )
            return rating_elem.text
        except:
            rating_elem = self.driver.find_element(By.XPATH, "//*[contains(text(), 'Рейтинг')]/following-sibling::*")
            return rating_elem.text

    def get_description(self) -> str:
        description_elem = WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located((By.XPATH, "//div[contains(@class, 'description') or contains(@class, 'synopsis')]"))
        )
        return description_elem.text