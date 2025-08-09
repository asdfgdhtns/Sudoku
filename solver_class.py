from sudoku_board_classes import SudokuBoard, SudokuCell
from itertools import combinations

class Solver:
    
    MAX_LOGIC_STEPS = 2  # Number of implemented logic steps

    def __init__(self):
        self.board: SudokuBoard = SudokuBoard()

    def set_board(self, board: SudokuBoard):
        """Set the Sudoku board to be solved."""
        self.board = board
        self.board.reset()  # Clear non-fixed cells and reset pencil marks
        self.board.selected_cell = (-1, -1)  # Deselect any selected cell
    
    def solve(self):
        """Solve the Sudoku puzzle, applying logic steps iteratively."""
        changed = False
        logic_step = 0
        while logic_step < self.MAX_LOGIC_STEPS:
            changed = self._apply_logic_step(logic_step)
            if changed:
                logic_step = 0
            else:
                logic_step += 1
    
    def _apply_logic_step(self, step: int) -> bool:
        """Apply a specific logic step to the Sudoku board."""
        if step == 0:
            return self._logic_pmark_conflicts()
        elif step == 1:
            return self._logic_naked_singles()
        elif step == 2:
            return self._logic_naked_groups(2)
        return False
    
    def _logic_pmark_conflicts(self) -> bool:
        """Clear pencil marks that conflict with existing values."""
        changed = False
        for row in range(9):
            for col in range(9):
                current_value = self.board.board[row][col].value
                if current_value == 0:
                    continue
                box_row = (row // 3) * 3
                box_col = (col // 3) * 3
                for cell in range(9):
                    if self.board.board[row][cell].pmarks[current_value]:
                        self.board.board[row][cell].pmarks[current_value] = False
                        changed = True
                    # Check adjacent column
                    if self.board.board[cell][col].pmarks[current_value]:
                        self.board.board[cell][col].pmarks[current_value] = False
                        changed = True
                    # Check adjacent box
                    if self.board.board[box_row + cell // 3][box_col + cell % 3].pmarks[current_value]:
                        self.board.board[box_row + cell // 3][box_col + cell % 3].pmarks[current_value] = False
                        changed = True
        return changed

    def _logic_naked_singles(self) -> bool:
        """Identify and clear naked singles in the Sudoku board."""
        for row in range(9):
            for col in range(9):
                cell = self.board.board[row][col]
                if cell.value == 0 and sum(cell.pmarks.values()) == 1:
                    # Find the single pencil mark
                    for pmark, marked in cell.pmarks.items():
                        if marked:
                            self.board.set_cell_value(pmark, row, col)
                            return True
        return False

    def _logic_naked_groups(self, group_size: int) -> bool:
        """Identify and clear naked groups of pencil marks."""
        changed = False

        for unit_type, index, unit in self.board.iter_units():
            found_group, positions = self._find_group(unit, group_size)
            if found_group and positions:
                for cell in unit:
                    if (cell.row, cell.col) not in positions:
                        for pmark in found_group:
                            if cell.pmarks[pmark]:
                                cell.pmarks[pmark] = False
                                changed = True
                if changed:
                    return True
        return False

    def _find_group(self, unit: list[SudokuCell], group_size: int) -> tuple[set[int] | None, list[tuple[int, int]] | None]:
        """Check if a group of cells has a naked group of pencil marks.
        Returns (group, positions) if found, else (None, None)."""
        unsolved_cells = [cell for cell in unit if cell.value == 0]

        for group in combinations(unsolved_cells, group_size):
            union = set()
            for cell in group:
                union |= {val for val, marked in cell.pmarks.items() if marked}
            if len(union) == group_size:
                # These cells are a naked group
                positions: list[tuple[int, int]] = [(cell.row, cell.col) for cell in group]
                found_group = union
                return found_group, positions
        
        return None, None
                
