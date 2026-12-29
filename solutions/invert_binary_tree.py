"""Invert a binary tree in place."""


def invert_tree(root):
    """Swap left and right children recursively and return the root."""
    if root is None:
        return None
    root.left, root.right = invert_tree(root.right), invert_tree(root.left)
    return root
