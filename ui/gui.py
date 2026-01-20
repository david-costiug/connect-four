from typing import Optional

import pygame

from service.ai_service import AIService, Difficulty
from domain.board import Board

# Board dimensions
ROW_COUNT = 6
COL_COUNT = 7
SQUARESIZE = 100
RADIUS = SQUARESIZE // 2 - 5
WIDTH = COL_COUNT * SQUARESIZE
HEIGHT = (ROW_COUNT + 1) * SQUARESIZE
SIZE = (WIDTH, HEIGHT)

# Colors
WHITE = (255, 255, 255)
BACKGROUND = (255, 232, 182)
BOARD_COLOR = (91, 145, 59)
RED = (255, 0, 0)
YELLOW = (255, 255, 0)
TEXT_COLOR = (217, 157, 129)
BUTTON_COLOR = (70, 130, 50)
BUTTON_HOVER = (90, 160, 70)

# UI layout constants
TITLE_Y = 100
SUBTITLE_Y = 180
BUTTON_WIDTH = 200
BUTTON_HEIGHT = 60
BUTTON_SPACING = 20
BUTTON_BORDER_RADIUS = 10
GAME_OVER_DELAY = 3000
LABEL_X = 40
LABEL_Y = 10

# Player constants
PLAYER_PIECE = 1
AI_PIECE = 2


class GUI:
    def __init__(self, board: Board, ai_service: AIService) -> None:
        """Initializes the Pygame UI with the provided board and AI service."""
        self.board = board
        self.ai_service = ai_service
        pygame.init()
        self.screen = pygame.display.set_mode(SIZE)
        pygame.display.set_caption("Connect Four")
        self.font = pygame.font.SysFont("monospace", 75)
        self.small_font = pygame.font.SysFont("monospace", 35)
        self.turn = 0
        self.game_over = False
        self.difficulty = Difficulty.MEDIUM

    def _get_cell_center(self, col: int, row: int) -> tuple[int, int]:
        """Returns the pixel center coordinates for a board cell."""
        x = col * SQUARESIZE + SQUARESIZE // 2
        y = HEIGHT - (row + 1) * SQUARESIZE + SQUARESIZE // 2
        return x, y

    def _get_grid_center(self, col: int, row: int) -> tuple[int, int]:
        """Returns the pixel center for grid drawing (before pieces)."""
        x = col * SQUARESIZE + SQUARESIZE // 2
        y = (row + 1) * SQUARESIZE + SQUARESIZE // 2
        return x, y

    def draw_button(self, text: str, x: int, y: int, width: int, height: int, hover: bool = False) -> pygame.Rect:
        """Draws a button on the screen and returns its rect for click detection."""
        color = BUTTON_HOVER if hover else BUTTON_COLOR
        rect = pygame.Rect(x, y, width, height)
        pygame.draw.rect(self.screen, color, rect, border_radius=BUTTON_BORDER_RADIUS)
        pygame.draw.rect(self.screen, WHITE, rect, 2, border_radius=BUTTON_BORDER_RADIUS)

        label = self.small_font.render(text, True, WHITE)
        label_rect = label.get_rect(center=rect.center)
        self.screen.blit(label, label_rect)
        return rect

    def show_difficulty_menu(self) -> Optional[Difficulty]:
        """Displays the difficulty selection menu and returns the selected difficulty."""
        selecting = True
        start_y = HEIGHT // 2 - 80

        buttons = [
            ("Easy", Difficulty.EASY),
            ("Medium", Difficulty.MEDIUM),
            ("Hard", Difficulty.HARD),
        ]

        while selecting:
            self.screen.fill(BACKGROUND)

            # Draw title
            title = self.font.render("Connect Four", True, TEXT_COLOR)
            title_rect = title.get_rect(center=(WIDTH // 2, TITLE_Y))
            self.screen.blit(title, title_rect)

            subtitle = self.small_font.render("Select Difficulty", True, TEXT_COLOR)
            subtitle_rect = subtitle.get_rect(center=(WIDTH // 2, SUBTITLE_Y))
            self.screen.blit(subtitle, subtitle_rect)

            mouse_pos = pygame.mouse.get_pos()
            button_rects = []

            for i, (text, diff) in enumerate(buttons):
                x = WIDTH // 2 - BUTTON_WIDTH // 2
                y = start_y + i * (BUTTON_HEIGHT + BUTTON_SPACING)
                rect = pygame.Rect(x, y, BUTTON_WIDTH, BUTTON_HEIGHT)
                hover = rect.collidepoint(mouse_pos)
                self.draw_button(text, x, y, BUTTON_WIDTH, BUTTON_HEIGHT, hover)
                button_rects.append((rect, diff))

            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    return None

                if event.type == pygame.MOUSEBUTTONDOWN:
                    for rect, diff in button_rects:
                        if rect.collidepoint(event.pos):
                            return diff

        return Difficulty.MEDIUM

    def draw_board(self) -> None:
        """Draws the current state of the board on the screen."""
        # Draw grid
        for r in range(ROW_COUNT):
            for c in range(COL_COUNT):
                pygame.draw.rect(self.screen, BOARD_COLOR, (c * SQUARESIZE, (r + 1) * SQUARESIZE, SQUARESIZE, SQUARESIZE))
                center = self._get_grid_center(c, r)
                pygame.draw.circle(self.screen, BACKGROUND, center, RADIUS)

        # Draw pieces
        for r in range(ROW_COUNT):
            for c in range(COL_COUNT):
                center = self._get_cell_center(c, r)
                if self.board.board_matrix[r][c] == PLAYER_PIECE:
                    pygame.draw.circle(self.screen, RED, center, RADIUS)
                elif self.board.board_matrix[r][c] == AI_PIECE:
                    pygame.draw.circle(self.screen, YELLOW, center, RADIUS)

        pygame.display.update()

    def _show_result(self, message: str, color: tuple = TEXT_COLOR) -> None:
        """Displays the game result message."""
        label = self.font.render(message, True, color)
        self.screen.blit(label, (LABEL_X, LABEL_Y))
        self.game_over = True

    def _handle_player_turn(self, event: pygame.event.Event) -> None:
        """Handles the player's turn based on mouse input."""
        pygame.draw.rect(self.screen, BACKGROUND, (0, 0, WIDTH, SQUARESIZE))
        posx = event.pos[0]
        col = posx // SQUARESIZE

        if self.board.is_valid_location(col):
            row = self.board.get_next_open_row(col)
            self.board.drop_piece(row, col, PLAYER_PIECE)

            if self.ai_service.check_win(PLAYER_PIECE):
                self._show_result("Player wins!")

            self.draw_board()
            self.turn = 1  # Switch to computer's turn

    def _handle_ai_turn(self) -> None:
        """Handles the AI's turn using the minimax algorithm."""
        col = self.ai_service.get_best_move(self.difficulty)

        if col is not None and self.board.is_valid_location(col):
            row = self.board.get_next_open_row(col)
            self.board.drop_piece(row, col, AI_PIECE)

            if self.ai_service.check_win(AI_PIECE):
                self._show_result("Computer wins!")

            self.draw_board()
        self.turn = 0  # Switch back to player's turn

    def _check_draw(self) -> None:
        """Checks if the game is a draw and displays the message."""
        if self.board.board_is_full() and not self.game_over:
            self._show_result("It's a draw!", WHITE)

    def start(self) -> None:
        """Main game loop for Pygame."""
        # Show difficulty selection menu
        selected_difficulty = self.show_difficulty_menu()
        if selected_difficulty is None:
            return  # User closed the window
        self.difficulty = selected_difficulty

        self.screen.fill(BACKGROUND)
        self.draw_board()

        while not self.game_over:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.game_over = True
                    pygame.quit()
                    return

                if event.type == pygame.MOUSEMOTION:
                    pygame.draw.rect(self.screen, BACKGROUND, (0, 0, WIDTH, SQUARESIZE))
                    posx = event.pos[0]
                    if self.turn == 0:
                        pygame.draw.circle(self.screen, RED, (posx, SQUARESIZE // 2), RADIUS)
                    pygame.display.update()

                if event.type == pygame.MOUSEBUTTONDOWN and self.turn == 0:
                    self._handle_player_turn(event)

            if self.turn == 1 and not self.game_over:
                self._handle_ai_turn()

            self._check_draw()

            if self.game_over:
                pygame.time.wait(GAME_OVER_DELAY)
