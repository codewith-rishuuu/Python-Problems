"""Validate binary search tree ordering with strict bounds."""


def is_valid_bst(root) -> bool:
    """Return whether a node tree with value/left/right fields is a valid BST."""
    def visit(node, low, high):
        if node is None:
            return True
        if not low < node.val < high:
            return False
        return visit(node.left, low, node.val) and visit(node.right, node.val, high)
    return visit(root, float("-inf"), float("inf"))
