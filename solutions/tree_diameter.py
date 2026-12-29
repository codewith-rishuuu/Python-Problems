"""Diameter of a binary tree measured in number of edges."""


def diameter(root) -> int:
    """Return the longest path between any two nodes; nodes use left/right."""
    best = 0
    def height(node):
        nonlocal best
        if node is None:
            return 0
        left_height = height(node.left)
        right_height = height(node.right)
        best = max(best, left_height + right_height)
        return 1 + max(left_height, right_height)
    height(root)
    return best
