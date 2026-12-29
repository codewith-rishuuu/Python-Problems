"""Validate a 9 by 9 Sudoku board."""
def is_valid_sudoku(board):
    if len(board) != 9 or any(len(row) != 9 for row in board):
        return False
    rows, columns, boxes = [set() for _ in range(9)], [set() for _ in range(9)], [set() for _ in range(9)]
    for row in range(9):
        for col in range(9):
            value = board[row][col]
            if value == ".":
                continue
            if value not in "123456789":
                return False
            box = (row // 3) * 3 + col // 3
            if value in rows[row] or value in columns[col] or value in boxes[box]:
                return False
            rows[row].add(value)
            columns[col].add(value)
            boxes[box].add(value)
    return True
