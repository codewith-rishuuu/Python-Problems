import unittest
from solutions.longest_increasing_subsequence import length_of_lis
from solutions.coin_change import min_coins, count_combinations
from solutions.min_cost_climbing_stairs import min_cost_climbing_stairs
from solutions.flood_fill import flood_fill
from solutions.spiral_matrix import spiral_order
from solutions.rotate_matrix import rotate_clockwise

class TestDynamicProgrammingExtras(unittest.TestCase):
    def test_lis(self):
        self.assertEqual(length_of_lis([10, 9, 2, 5, 3, 7, 101, 18]), 4)

    def test_coin_change(self):
        self.assertEqual(min_coins([1, 2, 5], 11), 3)
        self.assertEqual(min_coins([2], 3), -1)
        self.assertEqual(count_combinations([1, 2, 5], 5), 4)

    def test_stairs(self):
        self.assertEqual(min_cost_climbing_stairs([10, 15, 20]), 15)

class TestMatrixExtras(unittest.TestCase):
    def test_flood_fill(self):
        image = [[1, 1, 0], [1, 0, 0]]
        self.assertEqual(flood_fill(image, 0, 0, 2), [[2, 2, 0], [2, 0, 0]])

    def test_spiral(self):
        self.assertEqual(spiral_order([[1, 2, 3], [4, 5, 6], [7, 8, 9]]),
                         [1, 2, 3, 6, 9, 8, 7, 4, 5])

    def test_rotate(self):
        matrix = [[1, 2], [3, 4]]
        self.assertEqual(rotate_clockwise(matrix), [[3, 1], [4, 2]])

if __name__ == "__main__":
    unittest.main()
