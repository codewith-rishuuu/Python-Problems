"""Tests for dynamic programming, heaps, intervals and backtracking."""

import unittest

from solutions.dynamic_programming import (
    climbing_stairs, coin_change, longest_increasing_subsequence, minimum_path_sum,
)
from solutions.heaps import kth_largest, merge_k_sorted, top_k_frequent
from solutions.intervals import merge_intervals, can_attend_all_meetings, insert_interval
from solutions.backtracking import subsets, permutations, combination_sum
from solutions.hash_map import group_anagrams, longest_consecutive
from solutions.matrices import transpose, matrix_multiply, diagonal_sum


class AdvancedAlgorithmTests(unittest.TestCase):
    def test_dynamic_programming(self):
        self.assertEqual(climbing_stairs(5), 8)
        self.assertEqual(coin_change([1, 2, 5], 11), 3)
        self.assertEqual(coin_change([2], 3), -1)
        self.assertEqual(longest_increasing_subsequence([10, 9, 2, 5, 3, 7, 101, 18]), 4)
        self.assertEqual(minimum_path_sum([[1, 3, 1], [1, 5, 1], [4, 2, 1]]), 7)

    def test_heaps_and_intervals(self):
        self.assertEqual(kth_largest([3, 2, 1, 5, 6, 4], 2), 5)
        self.assertEqual(merge_k_sorted([[1, 4], [1, 3], [2, 6]]), [1, 1, 2, 3, 4, 6])
        self.assertEqual(top_k_frequent([1, 1, 1, 2, 2, 3], 2), [1, 2])
        self.assertEqual(merge_intervals([(1, 3), (2, 6), (8, 10)]), [(1, 6), (8, 10)])
        self.assertTrue(can_attend_all_meetings([(1, 2), (2, 3)]))
        self.assertEqual(insert_interval([(1, 2), (6, 9)], (2, 5)), [(1, 5), (6, 9)])

    def test_backtracking_and_hash_maps(self):
        self.assertEqual(len(subsets([1, 2, 3])), 8)
        self.assertEqual(len(permutations([1, 2, 3])), 6)
        self.assertEqual(combination_sum([2, 3, 6, 7], 7), [[2, 2, 3], [7]])
        groups = group_anagrams(["eat", "tea", "tan", "ate"])
        self.assertEqual(sorted(sorted(group) for group in groups),
                         [["ate", "eat", "tea"], ["tan"]])
        self.assertEqual(longest_consecutive([100, 4, 200, 1, 3, 2]), 4)

    def test_matrix_helpers(self):
        self.assertEqual(transpose([[1, 2], [3, 4]]), [[1, 3], [2, 4]])
        self.assertEqual(matrix_multiply([[1, 2]], [[3], [4]]), [[11]])
        self.assertEqual(diagonal_sum([[1, 2], [3, 4]]), 5)


if __name__ == "__main__":
    unittest.main()
