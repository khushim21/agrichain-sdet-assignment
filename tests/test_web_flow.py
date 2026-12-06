
import pytest
import time
from pages.home_page import HomePage
from pages.result_page import ResultPage


@pytest.mark.parametrize("test_input, expected", [
    ("abcabcbb", 3),
    ("bbbbb", 1),
    ("pwwkew", 3),
    ("", 0),
    ("abcdef", 6),
    ("aab", 2),
    ("abba", 2),
    ("dvdf", 3),
    ("aA", 2),
])


def test_string_input_result(driver, test_input, expected):
    home = HomePage(driver)
    result = ResultPage(driver)

    home.open()
    home.enter_input(test_input)

    time.sleep(3)  # Show the entered string for 3 seconds

    home.click_submit()

    time.sleep(5)  # Show the result for 5 seconds

    assert result.get_original_input() == test_input
    assert result.get_result() == str(expected)


def test_back_to_home(driver):
    home = HomePage(driver)
    result = ResultPage(driver)

    home.open()
    home.enter_input("abcabcbb")
    home.click_submit()

    result.click_back_home()

    assert driver.current_url.endswith("/qa/input")
