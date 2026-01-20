import math
from enum import Enum
from typing import List, Tuple, Optional, Generator

import numpy as np


class Difficulty(Enum):
    """Enum representing AI difficulty levels with corresponding search depths."""
    EASY = 2
    MEDIUM = 4
    HARD = 6


class AIService:
    """AI service implementing Minimax with alpha-beta pruning for Connect Four."""

    # Player constants
    PLAYER_PIECE = 1
    AI_PIECE = 2
    EMPTY = 0

    # Game constants
    WINDOW_SIZE = 4

    # Scoring constants
    WIN_SCORE = 100000000
    FOUR_IN_ROW = 100
    THREE_IN_ROW = 5
    TWO_IN_ROW = 2
    OPPONENT_THREE_PENALTY = 4
    CENTER_WEIGHT = 3

    def __init__(self, board) -> None:
        """Initializes the AI service with the game board."""
        self.board = board

    def _get_opponent(self, player: int) -> int:
        """Returns the opponent of the given player."""
        return self.PLAYER_PIECE if player == self.AI_PIECE else self.AI_PIECE

    def get_valid_moves(self) -> List[int]:
        """Returns valid columns ordered from center outward for better pruning."""
        center = self.board.col_count // 2
        order = [center]
        for i in range(1, center + 1):
            if center - i >= 0:
                order.append(center - i)
            if center + i < self.board.col_count:
                order.append(center + i)

        return [col for col in order if self.board.is_valid_location(col)]

    def is_terminal_node(self) -> Tuple[bool, Optional[int]]:
        """Checks if the game is over. Returns (is_terminal, winner or None)."""
        if self.board.board_is_full():
            return True, None

        for player in [self.PLAYER_PIECE, self.AI_PIECE]:
            if self.check_win(player):
                return True, player

        return False, None

    def _get_all_windows(self) -> Generator[List[int], None, None]:
        """Yields all possible 4-cell windows on the board."""
        matrix = self.board.board_matrix
        rows, cols, ws = self.board.row_count, self.board.col_count, self.WINDOW_SIZE

        # Horizontal windows
        for r in range(rows):
            for c in range(cols - ws + 1):
                yield [matrix[r][c + i] for i in range(ws)]

        # Vertical windows
        for r in range(rows - ws + 1):
            for c in range(cols):
                yield [matrix[r + i][c] for i in range(ws)]

        # Diagonal (positive slope) windows
        for r in range(rows - ws + 1):
            for c in range(cols - ws + 1):
                yield [matrix[r + i][c + i] for i in range(ws)]

        # Diagonal (negative slope) windows
        for r in range(ws - 1, rows):
            for c in range(cols - ws + 1):
                yield [matrix[r - i][c + i] for i in range(ws)]

    def check_win(self, player: int) -> bool:
        """Checks if the specified player has won."""
        return any(all(cell == player for cell in window) for window in self._get_all_windows())

    def evaluate_window(self, window: List[int], player: int) -> int:
        """Evaluates a window of 4 cells and returns a score."""
        opponent = self._get_opponent(player)
        player_count = window.count(player)
        empty_count = window.count(self.EMPTY)
        opponent_count = window.count(opponent)

        if player_count == self.WINDOW_SIZE:
            return self.FOUR_IN_ROW
        if player_count == 3 and empty_count == 1:
            return self.THREE_IN_ROW
        if player_count == 2 and empty_count == 2:
            return self.TWO_IN_ROW
        if opponent_count == 3 and empty_count == 1:
            return -self.OPPONENT_THREE_PENALTY
        return 0

    def evaluate_board(self, player: int) -> int:
        """Evaluates the entire board and returns a heuristic score."""
        center_col = self.board.col_count // 2
        center_count = int(np.sum(self.board.board_matrix[:, center_col] == player))
        score = center_count * self.CENTER_WEIGHT

        for window in self._get_all_windows():
            score += self.evaluate_window(window, player)

        return score

    def minimax(self, depth: int, alpha: float, beta: float, maximizing: bool) -> Tuple[Optional[int], float]:
        """Minimax algorithm with alpha-beta pruning."""
        valid_moves = self.get_valid_moves()
        is_terminal, winner = self.is_terminal_node()

        if depth == 0 or is_terminal:
            if is_terminal:
                if winner == self.AI_PIECE:
                    return None, self.WIN_SCORE
                if winner == self.PLAYER_PIECE:
                    return None, -self.WIN_SCORE
                return None, 0
            return None, self.evaluate_board(self.AI_PIECE)

        best_col = valid_moves[0] if valid_moves else None
        value = -math.inf if maximizing else math.inf
        piece = self.AI_PIECE if maximizing else self.PLAYER_PIECE

        for col in valid_moves:
            row = self.board.get_next_open_row(col)
            self.board.board_matrix[row][col] = piece
            _, new_score = self.minimax(depth - 1, alpha, beta, not maximizing)
            self.board.board_matrix[row][col] = self.EMPTY

            if maximizing and new_score > value or not maximizing and new_score < value:
                value, best_col = new_score, col

            if maximizing:
                alpha = max(alpha, value)
            else:
                beta = min(beta, value)

            if alpha >= beta:
                break

        return best_col, value

    def get_best_move(self, difficulty: Difficulty = Difficulty.MEDIUM) -> Optional[int]:
        """Gets the best move for the AI based on the difficulty level."""
        best_col, _ = self.minimax(difficulty.value, -math.inf, math.inf, True)
        return best_col
