"""Longest common subsequence length with O(min(m,n)) memory."""
def lcs_length(first, second):
    if len(second) > len(first):
        first, second = second, first
    previous = [0] * (len(second) + 1)
    for char_a in first:
        current = [0]
        for index, char_b in enumerate(second, 1):
            if char_a == char_b:
                current.append(previous[index - 1] + 1)
            else:
                current.append(max(previous[index], current[-1]))
        previous = current
    return previous[-1]
