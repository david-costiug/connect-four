from typing import Optional

import numpy

from service.ai_service import AIService, Difficulty
from domain.board import Board

# Player constants
PLAYER_PIECE = 1
AI_PIECE = 2


class ConsoleUi:
    def __init__(self, board: Board, ai_service: AIService) -> None:
        """Initializes the console UI with the provided board and AI service."""
        self.board = board
        self.ai_service = ai_service
        self.difficulty = Difficulty.MEDIUM

    def print_board(self) -> None:
        """Prints the current board state to the console."""
        print(numpy.flip(self.board.board_matrix, 0), end='\n')

    def select_difficulty(self) -> Difficulty:
        """Prompts the user to select a difficulty level."""
        print("\nSelect difficulty level:")
        print("1 - Easy")
        print("2 - Medium")
        print("3 - Hard")

        while True:
            try:
                choice = int(input("Enter your choice (1-3): "))
                if choice == 1:
                    return Difficulty.EASY
                elif choice == 2:
                    return Difficulty.MEDIUM
                elif choice == 3:
                    return Difficulty.HARD
                else:
                    print("Invalid choice! Please enter 1, 2, or 3.")
            except ValueError:
                print("Invalid input! Please enter a number.")

    def _handle_player_turn(self) -> Optional[bool]:
        """
        Handles the player's turn.

        Returns:
        Optional[bool]: True if game over, None to continue, False to retry.
        """
        try:
            col = int(input("Player make your move (0-6): "))
            if col < 0 or col >= self.board.col_count:
                print("Invalid move! Column out of range")
                return False

            if not self.board.is_valid_location(col):
                print("Invalid move! Column is full")
                return False

            row = self.board.get_next_open_row(col)
            self.board.drop_piece(row, col, PLAYER_PIECE)

            if self.ai_service.check_win(PLAYER_PIECE):
                self.print_board()
                print("Player wins!")
                return True

            return None  # Continue game
        except ValueError:
            print("Invalid entry! Please enter a number!")
            return False

    def _handle_ai_turn(self) -> Optional[bool]:
        """
        Handles the AI's turn.

        Returns:
        Optional[bool]: True if game over, None to continue.
        """
        col = self.ai_service.get_best_move(self.difficulty)

        if col is not None and self.board.is_valid_location(col):
            row = self.board.get_next_open_row(col)
            self.board.drop_piece(row, col, AI_PIECE)

            if self.ai_service.check_win(AI_PIECE):
                self.print_board()
                print("Computer wins!")
                return True

        self.print_board()
        return None

    def start(self) -> None:
        """Main game loop for the console UI."""
        game_over = False
        turn = 0

        # Select difficulty
        self.difficulty = self.select_difficulty()
        print(f"\nDifficulty set to: {self.difficulty.name}")

        print("\nThe matrix below is the representation of the connect 4 board")
        print("0 - empty space  1 - piece placed by the player  2 - piece placed by the computer")
        print("Good luck!\n")
        self.print_board()

        while not game_over:
            if self.board.board_is_full():
                print("The game is a draw!")
                break

            if turn == 0:
                result = self._handle_player_turn()
                if result is True:
                    break
                elif result is False:
                    continue  # Invalid input, retry
            else:
                result = self._handle_ai_turn()
                if result is True:
                    break

            turn = (turn + 1) % 2
