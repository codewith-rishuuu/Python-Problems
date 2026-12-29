"""Roman numeral conversion with validation."""

def to_roman(number: int) -> str:
    """Convert an integer from 1 through 3999 to Roman numerals."""
    if not 1 <= number <= 3999:
        raise ValueError("number must be between 1 and 3999")
    values = [
        (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
        (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
        (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I"),
    ]
    result = []
    for value, symbol in values:
        count, number = divmod(number, value)
        result.append(symbol * count)
    return "".join(result)


def from_roman(text: str) -> int:
    """Parse a canonical Roman numeral, rejecting invalid spellings."""
    values = {"I": 1, "V": 5, "X": 10, "L": 50,
              "C": 100, "D": 500, "M": 1000}
    if not text or any(char not in values for char in text):
        raise ValueError("invalid Roman numeral")
    total = 0
    for index, char in enumerate(text):
        value = values[char]
        if index + 1 < len(text) and value < values[text[index + 1]]:
            total -= value
        else:
            total += value
    if to_roman(total) != text:
        raise ValueError("non-canonical Roman numeral")
    return total
