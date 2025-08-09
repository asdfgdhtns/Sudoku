from sudoku_board_classes import SudokuBoard
import os

def save_board_values(filename: str, board: SudokuBoard) -> None:
    # Create the saves directory if it doesn't exist
    dir_name = os.path.dirname(filename)
    if dir_name:
        os.makedirs(dir_name, exist_ok=True)
    with open(filename, 'w') as f:
        for row in board.board:
            f.write(','.join(f"{cell.value}:{int(cell.is_fixed)}" for cell in row) + "\n")

def load_board_values(filename: str, board: SudokuBoard) -> None:
    try:
        with open(filename, 'r') as f:
            for row_index, line in enumerate(f):
                entries = line.strip().split(',')
                for col_index, entry in enumerate(entries):
                    value_str, fixed_str = entry.split(':')
                    cell = board.board[row_index][col_index]
                    cell.value = int(value_str)
                    cell.is_fixed = bool(int(fixed_str))
    except FileNotFoundError:
        return  # File not found, nothing to load
