"""Binary search tree implementation and traversal functions."""

class TreeNode:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def insert(root: TreeNode | None, value) -> TreeNode:
    """Insert value into a BST; duplicate values are ignored."""
    if root is None:
        return TreeNode(value)
    if value < root.value:
        root.left = insert(root.left, value)
    elif value > root.value:
        root.right = insert(root.right, value)
    return root


def search(root: TreeNode | None, value) -> TreeNode | None:
    """Find a value in a BST."""
    while root is not None:
        if root.value == value:
            return root
        root = root.left if value < root.value else root.right
    return None


def inorder(root: TreeNode | None) -> list:
    """Return values in ascending order for a valid BST."""
    result, stack, current = [], [], root
    while stack or current is not None:
        while current is not None:
            stack.append(current)
            current = current.left
        current = stack.pop()
        result.append(current.value)
        current = current.right
    return result


def tree_height(root: TreeNode | None) -> int:
    """Return tree height measured in nodes; empty tree has height zero."""
    if root is None:
        return 0
    return 1 + max(tree_height(root.left), tree_height(root.right))
