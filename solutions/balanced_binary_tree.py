"""Check whether a binary tree is height-balanced."""


def is_balanced(root) -> bool:
    """Return True if every node's subtree heights differ by at most one."""
    def height(node):
        if node is None:
            return 0
        left = height(node.left)
        if left == -1:
            return -1
        right = height(node.right)
        if right == -1 or abs(left - right) > 1:
            return -1
        return 1 + max(left, right)
    return height(root) != -1
