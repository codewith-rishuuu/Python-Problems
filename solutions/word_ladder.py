"""Shortest transformation sequence length using BFS."""
from collections import deque

def ladder_length(begin_word, end_word, word_list):
    words = set(word_list)
    if end_word not in words:
        return 0
    queue = deque([(begin_word, 1)])
    words.discard(begin_word)
    while queue:
        word, distance = queue.popleft()
        if word == end_word:
            return distance
        for i in range(len(word)):
            for code in range(ord("a"), ord("z") + 1):
                candidate = word[:i] + chr(code) + word[i + 1:]
                if candidate in words:
                    words.remove(candidate)
                    queue.append((candidate, distance + 1))
    return 0
