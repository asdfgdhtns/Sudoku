class SudokuCell:
    def __init__(self, row, col):
        self._row = row
        self._col = col
        self.value = 0
        self.is_fixed = False
        self.pmarks = {i: False for i in range(1, 10)}

    @property
    def row(self):
        return self._row

    @property
    def col(self):
        return self._col

class SudokuBoard:
    def __init__(self):
        # Define the board as a 9x9 grid of SudokuCell objects [row][col]
        self.board = [[SudokuCell(row, col) for col in range(9)] for row in range(9)]
        self.selected_cell: tuple[int, int] = (-1, -1)  # No cell selected initially

    def select_cell(self, row: int, col: int):
        self.selected_cell = (row, col)

    def move_selection(self, row_offset: int, col_offset: int):
        if self.selected_cell != (-1, -1):
            row, col = self.selected_cell
            new_row = (row + row_offset) % 9
            new_col = (col + col_offset) % 9
            self.select_cell(new_row, new_col)

    def deselect_cell(self):
        self.selected_cell = (-1, -1)
    
    def set_cell_value(self, value: int = -1, row: int = -1, col: int = -1, is_fixed: bool = False, overwrite: bool = False):
        if row == -1 or col == -1:
            row, col = self.selected_cell
        cell = self.board[row][col]
        if value == -1:
            value = cell.value
        if not cell.is_fixed or overwrite:
            cell.value = value
            if value:
                cell.pmarks = {i: False for i in range(1, 10)}
            cell.is_fixed = is_fixed
    
    def reset(self):
        """Resets the pmarks and clears non-fixed cells."""
        for row in self.board:
            for cell in row:
                if cell.is_fixed:
                    cell.pmarks = {i: False for i in range(1, 10)}
                else:
                    cell.value = 0
                    cell.pmarks = {i: True for i in range(1, 10)}
    
    def iter_units(self):
        """Yields every unit (row, column, box) as (unit_type, index, [cells])."""
        # Rows
        for row in range(9):
            yield ("row", row, [self.board[row][col] for col in range(9)])

        # Columns
        for col in range(9):
            yield ("col", col, [self.board[row][col] for row in range(9)])

        # Boxes
        for box_row in range(3):
            for box_col in range(3):
                index = 3 * box_row + box_col
                cells = [
                    self.board[r][c]
                    for r in range(box_row * 3, box_row * 3 + 3)
                    for c in range(box_col * 3, box_col * 3 + 3)
                ]
                yield ("box", index, cells)
