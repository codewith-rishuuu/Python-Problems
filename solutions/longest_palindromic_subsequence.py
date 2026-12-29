"""Longest palindromic subsequence length using interval DP."""


def longest_palindromic_subsequence(text: str) -> int:
    """Return the length of a longest palindromic subsequence in O(n^2)."""
    n = len(text)
    dp = [1] * n
    for left in range(n - 1, -1, -1):
        diagonal = 0
        for right in range(left + 1, n):
            old = dp[right]
            if text[left] == text[right]:
                dp[right] = diagonal + 2
            else:
                dp[right] = max(dp[right], dp[right - 1])
            diagonal = old
    return dp[-1] if n else 0
