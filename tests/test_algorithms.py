"""Regression tests for reusable array, string, search and DP algorithms."""

import unittest

from solutions.arrays import (
    maximum_subarray_sum, merge_sorted, move_zeroes,
    remove_duplicates_sorted, rotate_right, two_sum,
)
from solutions.strings import (
    are_anagrams, first_unique_character, is_palindrome,
    longest_common_prefix, reverse_words,
)
from solutions.searching import binary_search, lower_bound, upper_bound
from solutions.sorting import bubble_sort, insertion_sort, selection_sort
from solutions.sliding_window import (
    longest_unique_substring, max_sum_subarray, minimum_subarray_length,
)
from solutions.two_pointers import container_max_area, is_subsequence, pair_with_sum


class ArrayAlgorithmTests(unittest.TestCase):
    def test_two_sum_and_rotation(self):
        self.assertEqual(two_sum([2, 7, 11, 15], 9), (0, 1))
        self.assertIsNone(two_sum([1, 2], 8))
        self.assertEqual(rotate_right([1, 2, 3, 4], 1), [4, 1, 2, 3])

    def test_array_mutation_free_helpers(self):
        self.assertEqual(remove_duplicates_sorted([1, 1, 2, 3, 3]), [1, 2, 3])
        self.assertEqual(move_zeroes([0, 1, 0, 3]), [1, 3, 0, 0])
        self.assertEqual(merge_sorted([1, 3], [2, 4]), [1, 2, 3, 4])
        self.assertEqual(maximum_subarray_sum([-2, 1, -3, 4, -1, 2, 1]), 6)

    def test_string_helpers(self):
        self.assertTrue(is_palindrome("A man, a plan, a canal: Panama"))
        self.assertTrue(are_anagrams("Listen", "Silent"))
        self.assertEqual(first_unique_character("swiss"), 1)
        self.assertEqual(longest_common_prefix(["flower", "flow", "flight"]), "fl")
        self.assertEqual(reverse_words("  hello   world "), "world hello")

    def test_search_bounds(self):
        values = [1, 2, 2, 2, 5]
        self.assertEqual(binary_search(values, 5), 4)
        self.assertEqual(binary_search(values, 9), -1)
        self.assertEqual(lower_bound(values, 2), 1)
        self.assertEqual(upper_bound(values, 2), 4)

    def test_sorting_algorithms(self):
        values = [5, 1, 4, 2, 8]
        expected = [1, 2, 4, 5, 8]
        self.assertEqual(bubble_sort(values), expected)
        self.assertEqual(insertion_sort(values), expected)
        self.assertEqual(selection_sort(values), expected)
        self.assertEqual(values, [5, 1, 4, 2, 8])

    def test_sliding_window_and_two_pointers(self):
        self.assertEqual(max_sum_subarray([2, 1, 5, 1, 3, 2], 3), 9)
        self.assertEqual(longest_unique_substring("abcabcbb"), 3)
        self.assertEqual(minimum_subarray_length(7, [2, 3, 1, 2, 4, 3]), 2)
        self.assertEqual(pair_with_sum([1, 2, 4, 7], 6), (2, 4))
        self.assertTrue(is_subsequence("ace", "abcde"))
        self.assertEqual(container_max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]), 49)


if __name__ == "__main__":
    unittest.main()
