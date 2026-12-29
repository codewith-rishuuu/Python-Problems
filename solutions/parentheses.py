"""Bracket validation and parenthesis-generation exercises."""

def is_valid_brackets(text: str) -> bool:
    """Validate (), [] and {} nesting; ignore no other characters."""
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for char in text:
        if char in "([{":
            stack.append(char)
        elif char in pairs:
            if not stack or stack.pop() != pairs[char]:
                return False
        else:
            return False
    return not stack


def generate_parentheses(pairs: int) -> list[str]:
    """Generate all balanced strings containing pairs opening/closing brackets."""
    if pairs < 0:
        raise ValueError("pairs must be non-negative")
    result = []

    def build(current, opened, closed):
        if len(current) == 2 * pairs:
            result.append(current)
            return
        if opened < pairs:
            build(current + "(", opened + 1, closed)
        if closed < opened:
            build(current + ")", opened, closed + 1)

    build("", 0, 0)
    return result
