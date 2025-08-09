import pygame
from sudoku_board_classes import SudokuBoard

class Renderer:
    TILE_SIZE = 75  # Size of each tile in pixels
    BOARD_POS = (50, 50)  # Position of the board on the screen
    GRID_LINE_WIDTH = 2  # Width of the grid lines
    CELL_SPACING = TILE_SIZE + GRID_LINE_WIDTH  # Space between cells, including grid lines

    # Colors used in the rendering
    BACKGROUND_COLOR = (15, 5, 25)  # Deep purple-black, blacklight club base
    CELL_COLORS = {
        'fixed': (35, 10, 50),        # Muted violet for fixed cells
        'editable': (10, 20, 40),     # Dim indigo for editable cells
        'highlighted': (50, 0, 40)    # Dark magenta highlight, rich but subdued
    }
    NUMBER_COLORS = {
        'fixed': (180, 255, 180),     # Soft neon green for fixed numbers
        'editable': (120, 200, 255)   # Muted cyan for editable numbers
    }
    GRIDLINE_COLORS = {
        'major': (255, 100, 200),     # Faded hot pink major lines
        'minor': (100, 80, 120)       # Desaturated purple minor lines
    }

    def __init__(self, screen: pygame.Surface, board: SudokuBoard):
        self.screen = screen
        self.board = board
        self.number_font = pygame.font.SysFont('Courier New', 50, bold=True)
        self.pmark_font = pygame.font.SysFont('Courier New', 20, bold=True)

    def draw_board(self):
        # Draw the background
        self.screen.fill(self.BACKGROUND_COLOR)
        # Draw tiles
        for row in range(9):
            for col in range(9):
                self.draw_tile(row, col)
        
        # Draw minor grid lines
        for i in range(1, 9):
            if i % 3 != 0:
                color = self.GRIDLINE_COLORS['minor']
                for j in range(self.GRID_LINE_WIDTH):
                    # Vertical lines
                    pygame.draw.line(self.screen, color,
                                    (self.BOARD_POS[0] + i * self.CELL_SPACING + j, self.BOARD_POS[1]),
                                    (self.BOARD_POS[0] + i * self.CELL_SPACING + j, self.BOARD_POS[1] + 9 * self.CELL_SPACING))
                    # Horizontal lines
                    pygame.draw.line(self.screen, color,
                                    (self.BOARD_POS[0], self.BOARD_POS[1] + i * self.CELL_SPACING + j),
                                    (self.BOARD_POS[0] + 9 * self.CELL_SPACING, self.BOARD_POS[1] + i * self.CELL_SPACING + j))

        # Draw major grid lines
        for i in range(0, 10, 3):
            color = self.GRIDLINE_COLORS['major']
            for j in range(self.GRID_LINE_WIDTH):
                # Vertical lines
                pygame.draw.line(self.screen, color,
                                (self.BOARD_POS[0] + i * self.CELL_SPACING + j, self.BOARD_POS[1]),
                                (self.BOARD_POS[0] + i * self.CELL_SPACING + j, self.BOARD_POS[1] + 9 * self.CELL_SPACING + j))
                # Horizontal lines
                pygame.draw.line(self.screen, color,
                                (self.BOARD_POS[0], self.BOARD_POS[1] + i * self.CELL_SPACING + j),
                                (self.BOARD_POS[0] + 9 * self.CELL_SPACING, self.BOARD_POS[1] + i * self.CELL_SPACING + j))

    def draw_tile(self, row: int, col: int):
        # Draw tile background
        cell = self.board.board[row][col]
        if (row, col) == self.board.selected_cell:
            tile_color = self.CELL_COLORS['highlighted']
        elif cell.is_fixed:
            tile_color = self.CELL_COLORS['fixed']
        else:
            tile_color = self.CELL_COLORS['editable']
        row_pos = self.BOARD_POS[1] + self.GRID_LINE_WIDTH + row * self.CELL_SPACING
        col_pos = self.BOARD_POS[0] + self.GRID_LINE_WIDTH + col * self.CELL_SPACING
        number_color = self.NUMBER_COLORS['fixed'] if cell.is_fixed else self.NUMBER_COLORS['editable']
        pygame.draw.rect(self.screen, tile_color, (col_pos, row_pos, self.TILE_SIZE, self.TILE_SIZE))
        if cell.value == 0:
            # Draw pencil marks
            for i, (pmark, active) in enumerate(cell.pmarks.items()):
                if active:
                    pmark_text = self.pmark_font.render(str(pmark), True, number_color)
                    px = col_pos + (1 + i % 3) * self.TILE_SIZE // 4
                    py = row_pos + (1 + i // 3) * self.TILE_SIZE // 4
                    pmark_rect = pmark_text.get_rect(center=(px, py))
                    self.screen.blit(pmark_text, pmark_rect)
        else:
            text_surface = self.number_font.render(str(cell.value), True, number_color)
            text_rect = text_surface.get_rect(center=(col_pos + self.TILE_SIZE // 2, row_pos + self.TILE_SIZE // 2))
            self.screen.blit(text_surface, text_rect)