"""Tests for additional array, greedy, DP, tree, and backtracking patterns."""

import unittest

from solutions.two_sum_sorted import two_sum_sorted
from solutions.three_sum import three_sum
from solutions.four_sum import four_sum
from solutions.first_missing_positive import first_missing_positive
from solutions.trapping_rain_water import trapped_water
from solutions.container_with_most_water import max_container_area
from solutions.partition_labels import partition_labels
from solutions.gas_station import can_complete_circuit
from solutions.jump_game import can_reach_end
from solutions.jump_game_min_steps import minimum_jumps
from solutions.coin_change_count import count_combinations
from solutions.target_sum import count_target_sum_ways
from solutions.decode_ways import count_decodings
from solutions.partition_equal_subset import can_partition_equally
from solutions.max_product_subarray import max_product_subarray
from solutions.min_path_sum import minimum_path_sum
from solutions.n_queens import solve_n_queens
from solutions.subsets import all_subsets
from solutions.permutations import unique_permutations
from solutions.combination_sum import combination_sum
from solutions.longest_palindromic_subsequence import longest_palindromic_subsequence
from solutions.edit_distance_optimized import edit_distance


class TestArrayAndGreedyPatterns(unittest.TestCase):
    def test_sum_and_placement(self):
        self.assertEqual(two_sum_sorted([2, 7, 11, 15], 9), (1, 2))
        self.assertEqual(three_sum([-1, 0, 1, 2, -1, -4]), [[-1, -1, 2], [-1, 0, 1]])
        self.assertEqual(four_sum([1, 0, -1, 0, -2, 2], 0), [[-2, -1, 1, 2], [-2, 0, 0, 2], [-1, 0, 0, 1]])
        self.assertEqual(first_missing_positive([3, 4, -1, 1]), 2)

    def test_greedy_patterns(self):
        self.assertEqual(trapped_water([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]), 6)
        self.assertEqual(max_container_area([1, 8, 6, 2, 5, 4, 8, 3, 7]), 49)
        self.assertEqual(partition_labels("ababcbacadefegdehijhklij"), [9, 7, 8])
        self.assertEqual(can_complete_circuit([1, 2, 3, 4, 5], [3, 4, 5, 1, 2]), 3)
        self.assertTrue(can_reach_end([2, 3, 1, 1, 4]))
        self.assertEqual(minimum_jumps([2, 3, 1, 1, 4]), 2)


class TestDynamicProgrammingPatterns(unittest.TestCase):
    def test_knapsack_style_dp(self):
        self.assertEqual(count_combinations([1, 2, 5], 5), 4)
        self.assertEqual(count_target_sum_ways([1, 1, 1, 1, 1], 3), 5)
        self.assertEqual(count_decodings("226"), 3)
        self.assertTrue(can_partition_equally([1, 5, 11, 5]))
        self.assertEqual(max_product_subarray([2, 3, -2, 4]), 6)
        self.assertEqual(minimum_path_sum([[1, 3, 1], [1, 5, 1], [4, 2, 1]]), 7)
        self.assertEqual(longest_palindromic_subsequence("bbbab"), 4)
        self.assertEqual(edit_distance("horse", "ros"), 3)


class TestBacktrackingPatterns(unittest.TestCase):
    def test_combinatorial_generation(self):
        self.assertEqual(len(solve_n_queens(4)), 2)
        self.assertEqual(len(all_subsets([1, 2, 3])), 8)
        self.assertEqual(len(unique_permutations([1, 1, 2])), 3)
        self.assertEqual(combination_sum([2, 3, 6, 7], 7), [[2, 2, 3], [7]])


if __name__ == "__main__":
    unittest.main()
