
def longest_substring_length(s: str) -> int:
    """
    Find the length of the longest substring
    without repeating characters.
    """

    last_seen = {}
    left = 0
    max_length = 0

    for right, char in enumerate(s):

        # Check if character is repeated
        # within the current window
        if char in last_seen and last_seen[char] >= left:
            left = last_seen[char] + 1

        # Store the latest position of character
        last_seen[char] = right

        # Calculate current window length
        current_length = right - left + 1

        max_length = max(max_length, current_length)

    return max_length


if __name__ == "__main__":

    test_inputs = [
        "abcabcbb",
        "bbbbb",
        "pwwkew",
        "",
        "abcdef",
        "aab",
        "abba",
        "dvdf"
    ]

    for value in test_inputs:
        print(
            f"Input: {value!r} | "
            f"Output: {longest_substring_length(value)}"
        )
