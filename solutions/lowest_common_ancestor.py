"""Lowest common ancestor in a binary tree with unique node values."""


def lowest_common_ancestor(root, first, second):
    """Return the LCA node, or None if either target is absent."""
    def search(node):
        if node is None:
            return None, 0
        left_node, left_count = search(node.left)
        right_node, right_count = search(node.right)
        own = int(node is first or node is second)
        count = left_count + right_count + own
        if count >= 2:
            return node, count
        return (left_node or right_node), count
    candidate, count = search(root)
    return candidate if count == 2 else None
