"""Group words that are anagrams of one another."""
from collections import defaultdict
from typing import List

def group_anagrams(words: List[str]) -> List[List[str]]:
    groups = defaultdict(list)
    for word in words:
        groups[tuple(sorted(word))].append(word)
    return list(groups.values())
