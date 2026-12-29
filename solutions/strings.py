"""String algorithms commonly used in coding interviews."""

def is_palindrome(text: str) -> bool:
    """Check palindrome after ignoring case and non-alphanumeric characters."""
    cleaned = "".join(char.casefold() for char in text if char.isalnum())
    return cleaned == cleaned[::-1]


def are_anagrams(first: str, second: str) -> bool:
    """Check whether two strings contain the same characters."""
    return sorted(first.casefold()) == sorted(second.casefold())


def first_unique_character(text: str) -> int:
    """Return index of first non-repeating character, or -1."""
    counts = {}
    for char in text:
        counts[char] = counts.get(char, 0) + 1
    return next((i for i, char in enumerate(text) if counts[char] == 1), -1)


def longest_common_prefix(words: list[str]) -> str:
    """Find the longest prefix shared by every string in words."""
    if not words:
        return ""
    prefix = words[0]
    for word in words[1:]:
        while not word.startswith(prefix):
            prefix = prefix[:-1]
            if not prefix:
                return ""
    return prefix


def reverse_words(sentence: str) -> str:
    """Reverse word order and normalize whitespace."""
    return " ".join(sentence.split()[::-1])


def character_frequency(text: str) -> dict[str, int]:
    """Count each character, preserving first-seen key order."""
    counts = {}
    for char in text:
        counts[char] = counts.get(char, 0) + 1
    return counts
