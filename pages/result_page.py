
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class ResultPage(BasePage):

    RESULT_TEXT = (By.ID, "result")
    ORIGINAL_INPUT = (By.ID, "originalInput")
    BACK_HOME_BUTTON = (By.ID, "backHome")

    def get_result(self):
        return self.get_text(self.RESULT_TEXT)

    def get_original_input(self):
        return self.get_attribute(
            self.ORIGINAL_INPUT, "data-input"
        )

    def click_back_home(self):
        self.click(self.BACK_HOME_BUTTON)

