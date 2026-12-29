"""Grid traversal algorithms for connected regions."""

from collections import deque


def count_islands(grid: list[list[str]]) -> int:
    """Count four-directionally connected groups of '1' cells."""
    if not grid:
        return 0
    width = len(grid[0])
    if any(len(row) != width for row in grid):
        raise ValueError("grid must be rectangular")
    visited = set()
    islands = 0
    for row in range(len(grid)):
        for column in range(width):
            if grid[row][column] != "1" or (row, column) in visited:
                continue
            islands += 1
            queue = deque([(row, column)])
            visited.add((row, column))
            while queue:
                current_row, current_column = queue.popleft()
                for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nr, nc = current_row + dr, current_column + dc
                    if (0 <= nr < len(grid) and 0 <= nc < width
                            and grid[nr][nc] == "1" and (nr, nc) not in visited):
                        visited.add((nr, nc))
                        queue.append((nr, nc))
    return islands


def flood_fill(image: list[list[int]], row: int, column: int, new_color: int):
    """Return a copied image with the connected region recolored."""
    if not image or not image[0]:
        return []
    if any(len(line) != len(image[0]) for line in image):
        raise ValueError("image must be rectangular")
    if not (0 <= row < len(image) and 0 <= column < len(image[0])):
        raise IndexError("starting pixel is outside image")
    result = [line[:] for line in image]
    old_color = result[row][column]
    if old_color == new_color:
        return result
    queue = deque([(row, column)])
    result[row][column] = new_color
    while queue:
        r, c = queue.popleft()
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if (0 <= nr < len(result) and 0 <= nc < len(result[0])
                    and result[nr][nc] == old_color):
                result[nr][nc] = new_color
                queue.append((nr, nc))
    return result
