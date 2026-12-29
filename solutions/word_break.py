"""Word-break dynamic programming and dictionary segmentation."""

def can_segment(text: str, dictionary: set[str]) -> bool:
    """Return True if text can be split into dictionary words."""
    if "" in dictionary:
        dictionary = {word for word in dictionary if word}
    reachable = [False] * (len(text) + 1)
    reachable[0] = True
    for end in range(1, len(text) + 1):
        reachable[end] = any(
            reachable[start] and text[start:end] in dictionary
            for start in range(end)
        )
    return reachable[-1]


def all_segmentations(text: str, dictionary: set[str]) -> list[list[str]]:
    """Return every dictionary-word segmentation of text."""
    memo = {}

    def build(start):
        if start == len(text):
            return [[]]
        if start in memo:
            return memo[start]
        answers = []
        for end in range(start + 1, len(text) + 1):
            word = text[start:end]
            if word in dictionary:
                answers.extend([[word] + tail for tail in build(end)])
        memo[start] = answers
        return answers

    return build(0)
