"""Find the k-th smallest value in a binary search tree."""


def kth_smallest(root, k: int):
    """Return the 1-based k-th smallest value, raising ValueError if absent."""
    if k <= 0:
        raise ValueError("k must be positive")
    stack, node = [], root
    while stack or node is not None:
        while node is not None:
            stack.append(node)
            node = node.left
        node = stack.pop()
        k -= 1
        if k == 0:
            return node.val
        node = node.right
    raise ValueError("k exceeds the number of tree nodes")
