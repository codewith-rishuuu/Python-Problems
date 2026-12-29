"""Count decodings of a digit string where 1 through 26 map to letters."""


def count_decodings(digits: str) -> int:
    """Return the number of valid decodings; leading or embedded zeroes matter."""
    if any(char not in "0123456789" for char in digits):
        raise ValueError("input must contain only decimal digits")
    if not digits or digits[0] == "0":
        return 0
    previous_two, previous_one = 1, 1
    for index in range(1, len(digits)):
        current = 0
        if digits[index] != "0":
            current += previous_one
        pair = int(digits[index - 1:index + 1])
        if 10 <= pair <= 26:
            current += previous_two
        previous_two, previous_one = previous_one, current
    return previous_one
