"""Backtracking solution for word search in a character grid."""


def exists(board: list, word: str) -> bool:
    """Return whether word can be formed by adjacent cells without reuse."""
    if word == "":
        return True
    if not board or not board[0]:
        return False
    rows, cols = len(board), len(board[0])
    if any(len(row) != cols for row in board):
        raise ValueError("board must be rectangular")
    if len(word) > rows * cols:
        return False

    def search(row, col, index):
        if index == len(word):
            return True
        if not (0 <= row < rows and 0 <= col < cols):
            return False
        if board[row][col] != word[index]:
            return False
        char = board[row][col]
        board[row][col] = None
        found = (search(row + 1, col, index + 1) or
                 search(row - 1, col, index + 1) or
                 search(row, col + 1, index + 1) or
                 search(row, col - 1, index + 1))
        board[row][col] = char
        return found

    for row in range(rows):
        for col in range(cols):
            if search(row, col, 0):
                return True
    return False
