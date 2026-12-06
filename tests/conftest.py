
import os
import time
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service


@pytest.fixture
def driver():
    chrome_options = Options()

    # Optional Chrome browser path.
    # Chrome is detected automatically if this is not configured.
    chrome_binary = os.getenv("CHROME_BINARY")

    if chrome_binary:
        chrome_options.binary_location = chrome_binary

    chrome_options.add_argument("--start-maximized")
    chrome_options.add_argument("--disable-extensions")
    chrome_options.add_argument("--disable-notifications")
    chrome_options.add_argument("--disable-dev-shm-usage")

    # Optional ChromeDriver path.
    # Selenium Manager handles driver management by default.
    chromedriver_path = os.getenv("CHROMEDRIVER_PATH")

    if chromedriver_path:
        service = Service(executable_path=chromedriver_path)
    else:
        service = Service()

    browser = webdriver.Chrome(
        service=service,
        options=chrome_options
    )

    browser.set_page_load_timeout(20)
    browser.implicitly_wait(2)

    yield browser

    time.sleep(3)  # Keep browser open for 3 seconds after each test

    try:
       browser.quit()
    except Exception:
       pass
