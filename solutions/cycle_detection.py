"""Cycle detection for linked lists and directed graphs."""

def has_linked_list_cycle(head) -> bool:
    """Detect a linked-list cycle using Floyd's tortoise and hare."""
    slow = fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False


def has_directed_cycle(graph: dict) -> bool:
    """Detect a directed cycle using three-color DFS."""
    white, gray, black = 0, 1, 2
    nodes = set(graph)
    for neighbors in graph.values():
        nodes.update(neighbors)
    color = {node: white for node in nodes}

    def visit(node):
        color[node] = gray
        for neighbor in graph.get(node, []):
            if color[neighbor] == gray:
                return True
            if color[neighbor] == white and visit(neighbor):
                return True
        color[node] = black
        return False

    return any(color[node] == white and visit(node) for node in nodes)
