"""Right-side view of a binary tree."""

from collections import deque


def right_side_view(root) -> list:
    """Return the last visible value at each depth, from top to bottom."""
    if root is None:
        return []
    result, queue = [], deque([root])
    while queue:
        width = len(queue)
        for index in range(width):
            node = queue.popleft()
            if index == width - 1:
                result.append(node.val)
            if node.left is not None:
                queue.append(node.left)
            if node.right is not None:
                queue.append(node.right)
    return result
