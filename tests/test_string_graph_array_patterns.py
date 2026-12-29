"""Regression tests for the latest string, graph, and array algorithms."""

import unittest

from solutions.rabin_karp import find_occurrences as rabin_karp
from solutions.z_algorithm import find_occurrences as z_search
from solutions.manacher import longest_palindrome
from solutions.min_window_substring import min_window
from solutions.longest_unique_substring import longest_unique_length, longest_unique_substring
from solutions.search_rotated_array import search_rotated
from solutions.quickselect import kth_largest
from solutions.top_k_frequent import top_k_frequent
from solutions.insert_interval import insert_interval
from solutions.course_schedule import can_finish_courses
from solutions.kruskal_mst import minimum_spanning_tree as kruskal_mst
from solutions.prim_mst import minimum_spanning_tree as prim_mst
from solutions.max_subarray_circular import max_subarray_sum_circular
from solutions.lis_reconstruction import longest_increasing_subsequence
from solutions.word_search import exists
from solutions.median_two_sorted_arrays import find_median_sorted_arrays
from solutions.stock_with_cooldown import max_profit


class TestStringAlgorithms(unittest.TestCase):
    def test_rabin_karp_and_z_search(self):
        self.assertEqual(rabin_karp("aaaaa", "aa"), [0, 1, 2, 3])
        self.assertEqual(z_search("ababa", "aba"), [0, 2])
        self.assertEqual(rabin_karp("abc", ""), [0, 1, 2, 3])
        self.assertEqual(z_search("abc", "long"), [])

    def test_palindrome_and_windows(self):
        self.assertEqual(longest_palindrome("babad"), "bab")
        self.assertEqual(min_window("ADOBECODEBANC", "ABC"), "BANC")
        self.assertEqual(min_window("a", "aa"), "")
        self.assertEqual(longest_unique_length("abcabcbb"), 3)
        self.assertEqual(len(longest_unique_substring("pwwkew")), 3)


class TestArrayAlgorithms(unittest.TestCase):
    def test_search_and_selection(self):
        self.assertEqual(search_rotated([4, 5, 6, 7, 0, 1, 2], 0), 4)
        self.assertEqual(search_rotated([1], 2), -1)
        self.assertEqual(kth_largest([3, 2, 1, 5, 6, 4], 2), 5)
        self.assertEqual(top_k_frequent([1, 1, 1, 2, 2, 3], 2), [1, 2])

    def test_intervals_and_subarrays(self):
        self.assertEqual(insert_interval([[1, 3], [6, 9]], [2, 5]), [[1, 5], [6, 9]])
        self.assertEqual(max_subarray_sum_circular([5, -3, 5]), 10)
        self.assertEqual(max_subarray_sum_circular([-3, -2, -3]), -2)
        self.assertEqual(find_median_sorted_arrays([1, 3], [2]), 2.0)
        self.assertEqual(find_median_sorted_arrays([1, 2], [3, 4]), 2.5)

    def test_lis_reconstruction(self):
        result = longest_increasing_subsequence([10, 9, 2, 5, 3, 7, 101, 18])
        self.assertEqual(len(result), 4)
        self.assertTrue(all(a < b for a, b in zip(result, result[1:])))


class TestGraphAndDynamicProgramming(unittest.TestCase):
    def test_course_schedule(self):
        self.assertTrue(can_finish_courses(2, [[1, 0]]))
        self.assertFalse(can_finish_courses(2, [[1, 0], [0, 1]]))

    def test_spanning_trees(self):
        kruskal_edges = [(1, 0, 1), (4, 0, 2), (2, 1, 2), (3, 1, 3), (5, 2, 3)]
        prim_edges = [(0, 1, 1), (0, 2, 4), (1, 2, 2), (1, 3, 3), (2, 3, 5)]
        self.assertEqual(kruskal_mst(4, kruskal_edges)[0], 6)
        self.assertEqual(prim_mst(4, prim_edges)[0], 6)

    def test_word_search_and_stock_cooldown(self):
        board = [list("ABCE"), list("SFCS"), list("ADEE")]
        self.assertTrue(exists(board, "ABCCED"))
        self.assertFalse(exists(board, "ABCB"))
        self.assertEqual(max_profit([1, 2, 3, 0, 2]), 3)


if __name__ == "__main__":
    unittest.main()
