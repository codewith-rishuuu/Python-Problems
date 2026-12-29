"""Tests for stack, queue, linked list, tree and graph structures."""

import unittest

from solutions.stack_queue import Queue, Stack
from solutions.linked_list import LinkedList
from solutions.trees import TreeNode, insert, inorder, search, tree_height
from solutions.graphs import breadth_first_search, depth_first_search, has_path


class StackQueueTests(unittest.TestCase):
    def test_stack_order_and_empty_error(self):
        stack = Stack()
        stack.push(10)
        stack.push(20)
        self.assertEqual(stack.pop(), 20)
        self.assertEqual(stack.peek(), 10)
        self.assertEqual(len(stack), 1)
        with self.assertRaises(IndexError):
            Stack().pop()

    def test_queue_order(self):
        queue = Queue()
        queue.enqueue("first")
        queue.enqueue("second")
        self.assertEqual(queue.dequeue(), "first")
        self.assertEqual(queue.dequeue(), "second")
        self.assertTrue(queue.is_empty())


class LinkedListTests(unittest.TestCase):
    def test_append_prepend_find_delete(self):
        linked = LinkedList([2, 3])
        linked.prepend(1)
        linked.append(4)
        self.assertEqual(linked.to_list(), [1, 2, 3, 4])
        self.assertIsNotNone(linked.find(3))
        self.assertTrue(linked.delete(4))
        self.assertFalse(linked.delete(99))
        self.assertEqual(linked.to_list(), [1, 2, 3])


class TreeGraphTests(unittest.TestCase):
    def test_bst_operations(self):
        root = None
        for value in [5, 3, 7, 2, 4, 6, 8]:
            root = insert(root, value)
        self.assertEqual(inorder(root), [2, 3, 4, 5, 6, 7, 8])
        self.assertEqual(search(root, 6).value, 6)
        self.assertIsNone(search(root, 10))
        self.assertEqual(tree_height(root), 3)

    def test_graph_traversals(self):
        graph = {1: [2, 3], 2: [4], 3: [], 4: []}
        self.assertEqual(breadth_first_search(graph, 1), [1, 2, 3, 4])
        self.assertEqual(depth_first_search(graph, 1), [1, 2, 4, 3])
        self.assertTrue(has_path(graph, 1, 4))
        self.assertFalse(has_path(graph, 3, 4))


if __name__ == "__main__":
    unittest.main()
