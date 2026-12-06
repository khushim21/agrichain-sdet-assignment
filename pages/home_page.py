
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from config.config import INPUT_URL


class HomePage(BasePage):

    INPUT_FIELD = (By.ID, "inputString")
    SUBMIT_BUTTON = (By.ID, "submitBtn")

    def open(self):
        self.driver.get(INPUT_URL)

    def enter_input(self, text):
        self.enter_text(self.INPUT_FIELD, text)

    def click_submit(self):
        self.click(self.SUBMIT_BUTTON)
