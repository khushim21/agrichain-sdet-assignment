
import pytest

from problem1 import longest_substring_length


@pytest.mark.parametrize(
    "input_string, expected",
    [
        ("abcabcbb", 3),
        ("bbbbb", 1),
        ("pwwkew", 3),
        ("", 0),
        ("abcdef", 6),
        ("aab", 2),
        ("abba", 2),
        ("dvdf", 3),
        ("aA", 2),
        ("12345123", 5),
        ("a b a", 3),
        ("!@#!", 3),
    ]
)
def test_longest_substring(input_string, expected):

    actual = longest_substring_length(input_string)

    assert actual == expected
