"""Tests for additional data structures and string/matrix algorithms."""

import unittest

from solutions.lru_cache import LRUCache
from solutions.min_stack import MinStack
from solutions.kmp import find_substring, prefix_function
from solutions.matrix_traversal import spiral_order, rotate_clockwise
from solutions.binary_tree import level_order, count_nodes, is_balanced
from solutions.trees import TreeNode


class CacheStackTests(unittest.TestCase):
    def test_lru_eviction_order(self):
        cache = LRUCache(2)
        cache.put(1, "one")
        cache.put(2, "two")
        self.assertEqual(cache.get(1), "one")
        cache.put(3, "three")
        self.assertEqual(cache.get(2), -1)
        self.assertEqual(cache.get(3), "three")

    def test_min_stack(self):
        stack = MinStack()
        stack.push(3)
        stack.push(1)
        stack.push(2)
        self.assertEqual(stack.get_min(), 1)
        stack.pop()
        self.assertEqual(stack.get_min(), 1)
        stack.pop()
        self.assertEqual(stack.get_min(), 3)


class PatternAndMatrixTests(unittest.TestCase):
    def test_kmp(self):
        self.assertEqual(prefix_function("ababaca"), [0, 0, 1, 2, 3, 0, 1])
        self.assertEqual(find_substring("abxabcabcaby", "abcaby"), 6)
        self.assertEqual(find_substring("hello", ""), 0)
        self.assertEqual(find_substring("hello", "xyz"), -1)

    def test_matrix_traversal(self):
        self.assertEqual(spiral_order([[1, 2, 3], [4, 5, 6], [7, 8, 9]]),
                         [1, 2, 3, 6, 9, 8, 7, 4, 5])
        self.assertEqual(rotate_clockwise([[1, 2], [3, 4]]), [[3, 1], [4, 2]])


class BinaryTreeTests(unittest.TestCase):
    def test_level_order_and_balance(self):
        root = TreeNode(1, TreeNode(2), TreeNode(3))
        self.assertEqual(level_order(root), [[1], [2, 3]])
        self.assertEqual(count_nodes(root), 3)
        self.assertTrue(is_balanced(root))
        root.left.left = TreeNode(4)
        root.left.left.left = TreeNode(5)
        self.assertFalse(is_balanced(root))


if __name__ == "__main__":
    unittest.main()
