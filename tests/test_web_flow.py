
import pytest

from pages.home_page import HomePage
from pages.result_page import ResultPage
from problem1 import longest_substring_length


@pytest.mark.parametrize("test_input", [
    "abcabcbb",
    "bbbbb",
    "pwwkew",
    "",
    "abcdef",
    "aab",
    "abba",
    "dvdf",
    "aA",
])

def test_string_input_result(driver, test_input):
    home = HomePage(driver)
    result = ResultPage(driver)

    home.open()
    home.enter_input(test_input)
    home.click_submit()

    expected = longest_substring_length(test_input)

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
