"""Tests for sorting, DP, grid traversal and parsing additions."""

import unittest

from solutions.merge_sort import merge_sort
from solutions.quick_sort import quick_sort
from solutions.edit_distance import levenshtein_distance, longest_common_subsequence
from solutions.knapsack import knapsack_01
from solutions.grid_search import count_islands, flood_fill
from solutions.roman_numerals import to_roman, from_roman
from solutions.cycle_detection import has_directed_cycle
from solutions.word_break import can_segment, all_segmentations


class NewTopicTests(unittest.TestCase):
    def test_sorting(self):
        values = [4, 1, 3, 1, 2]
        self.assertEqual(merge_sort(values), [1, 1, 2, 3, 4])
        self.assertEqual(quick_sort(values[:]), [1, 1, 2, 3, 4])
        self.assertEqual(values, [4, 1, 3, 1, 2])

    def test_dynamic_programming(self):
        self.assertEqual(levenshtein_distance("kitten", "sitting"), 3)
        self.assertEqual(longest_common_subsequence("abcde", "ace"), 3)
        self.assertEqual(knapsack_01([1, 3, 4], [15, 20, 30], 4), 35)

    def test_grid_algorithms(self):
        self.assertEqual(count_islands([list("110"), list("010"), list("001")]), 2)
        self.assertEqual(flood_fill([[1, 1], [1, 0]], 0, 0, 2), [[2, 2], [2, 0]])

    def test_roman_numerals(self):
        self.assertEqual(to_roman(1994), "MCMXCIV")
        self.assertEqual(from_roman("MCMXCIV"), 1994)
        with self.assertRaises(ValueError):
            from_roman("IIII")

    def test_graph_cycle_and_word_break(self):
        self.assertTrue(has_directed_cycle({1: [2], 2: [1]}))
        self.assertFalse(has_directed_cycle({1: [2], 2: []}))
        dictionary = {"leet", "code"}
        self.assertTrue(can_segment("leetcode", dictionary))
        self.assertEqual(all_segmentations("leetcode", dictionary), [["leet", "code"]])


if __name__ == "__main__":
    unittest.main()
