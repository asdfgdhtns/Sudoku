import pygame
from draw_utils import Renderer
from sudoku_board_classes import SudokuBoard
from input_handler import InputHandler
from io_utils import save_board_values, load_board_values

def main():
    SCREEN_WIDTH = 1000
    SCREEN_HEIGHT = 1000

    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Sudoku Solver")

    board = SudokuBoard()
    renderer = Renderer(screen, board)
    input_handler = InputHandler(renderer, board)

    load_board_values('saves/autosave.txt', board)

    clock = pygame.time.Clock()
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            input_handler.handle_event(event)

        renderer.draw_board()
        pygame.display.flip()  # Update the display
        clock.tick(60)  # Cap the frame rate at 60 FPS

    save_board_values('saves/autosave.txt', board)
    pygame.quit()

if __name__ == "__main__":
    main()