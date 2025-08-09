from draw_utils import Renderer
from sudoku_board_classes import SudokuBoard
import pygame

class InputHandler:
    def __init__(self, renderer: Renderer, board: SudokuBoard):
        self.renderer = renderer
        self.board = board
    
    def handle_event(self, event: pygame.event.Event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                mouse_x, mouse_y = event.pos
                board_pos = self._get_board_position(mouse_x, mouse_y)
                if board_pos:
                    self._handle_board_click(board_pos)
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                self.board.deselect_cell()
            elif event.key == pygame.K_RIGHT:
                self.board.move_selection(0, 1)
            elif event.key == pygame.K_LEFT:
                self.board.move_selection(0, -1)
            elif event.key == pygame.K_DOWN:
                self.board.move_selection(1, 0)
            elif event.key == pygame.K_UP:
                self.board.move_selection(-1, 0)
            elif pygame.K_1 <= event.key <= pygame.K_9 or pygame.K_KP1 <= event.key <= pygame.K_KP9:
                value = event.key - pygame.K_1 + 1 if event.key < pygame.K_KP1 else event.key - pygame.K_KP1 + 1
                if self.board.selected_cell != (-1, -1):
                    self.board.set_cell_value(value, is_fixed=True, overwrite=True)
            elif event.key == pygame.K_DELETE or event.key == pygame.K_BACKSPACE:
                if self.board.selected_cell != (-1, -1):
                    row, col = self.board.selected_cell
                    self.board.set_cell_value(0, is_fixed=False, overwrite=True)
            elif event.key == pygame.K_f:
                if self.board.selected_cell != (-1, -1):
                    row, col = self.board.selected_cell
                    self.board.set_cell_value(self.board.board[row][col].value, is_fixed=True)
            elif event.key == pygame.K_F1:
                # HACK: Temporary solver trigger for testing
                from solver_class import Solver
                solver = Solver()
                solver.set_board(self.board)
                solver.solve()

    def _get_board_position(self, mouse_x, mouse_y):
        """Convert mouse position to board coordinates."""
        row = (mouse_y - self.renderer.BOARD_POS[1] + self.renderer.GRID_LINE_WIDTH) // self.renderer.CELL_SPACING
        col = (mouse_x - self.renderer.BOARD_POS[0] + self.renderer.GRID_LINE_WIDTH) // self.renderer.CELL_SPACING
        if 0 <= row < 9 and 0 <= col < 9:
            return row, col
        return None

    def _handle_board_click(self, board_pos):
        """Handle click on the board."""
        row, col = board_pos
        if self.board.selected_cell == (row, col):
            self.board.deselect_cell()
        else:
            self.board.select_cell(row, col)
