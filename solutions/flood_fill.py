"""Four-direction flood fill for rectangular grids."""
from collections import deque

def flood_fill(image, start_row, start_col, new_color):
    if not image or not image[0]:
        return image
    rows, cols = len(image), len(image[0])
    if any(len(row) != cols for row in image):
        raise ValueError("image must be rectangular")
    if not (0 <= start_row < rows and 0 <= start_col < cols):
        raise IndexError("starting coordinate out of range")
    original = image[start_row][start_col]
    if original == new_color:
        return image
    queue = deque([(start_row, start_col)])
    image[start_row][start_col] = new_color
    while queue:
        row, col = queue.popleft()
        for nr, nc in ((row-1,col),(row+1,col),(row,col-1),(row,col+1)):
            if 0 <= nr < rows and 0 <= nc < cols and image[nr][nc] == original:
                image[nr][nc] = new_color
                queue.append((nr, nc))
    return image
