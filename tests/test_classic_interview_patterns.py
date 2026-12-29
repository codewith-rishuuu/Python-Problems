import unittest
from solutions.kadane import max_subarray_sum
from solutions.majority_element import majority_element
from solutions.product_except_self import product_except_self
from solutions.unique_paths import unique_paths, unique_paths_with_obstacles
from solutions.house_robber import rob, rob_circular
from solutions.longest_common_subsequence import lcs_length
from solutions.valid_parentheses import is_valid_parentheses
from solutions.temperature_wait import daily_temperatures
from solutions.merge_sorted_arrays import merge_sorted
from solutions.valid_sudoku import is_valid_sudoku

class TestInterviewPatterns(unittest.TestCase):
    def test_arrays(self):
        self.assertEqual(max_subarray_sum([-2,1,-3,4,-1,2,1,-5,4]), 6)
        self.assertEqual(majority_element([2,2,1,1,1,2,2]), 2)
        self.assertEqual(product_except_self([1,2,3,4]), [24,12,8,6])

    def test_dynamic_programming(self):
        self.assertEqual(unique_paths(3, 7), 28)
        self.assertEqual(unique_paths_with_obstacles([[0,0,0],[0,1,0],[0,0,0]]), 2)
        self.assertEqual(rob([2,7,9,3,1]), 12)
        self.assertEqual(rob_circular([2,3,2]), 3)
        self.assertEqual(lcs_length("abcde", "ace"), 3)

    def test_stack_and_merge(self):
        self.assertTrue(is_valid_parentheses("({[]})"))
        self.assertFalse(is_valid_parentheses("([)]"))
        self.assertEqual(daily_temperatures([73,74,75,71,69,72,76,73]), [1,1,4,2,1,1,0,0])
        self.assertEqual(merge_sorted([1,3,5], [2,4,6]), [1,2,3,4,5,6])

    def test_sudoku_shape(self):
        self.assertFalse(is_valid_sudoku([["."]]))

if __name__ == "__main__":
    unittest.main()
