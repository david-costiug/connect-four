import unittest
from domain.board import Board
from service.ai_service import AIService, Difficulty


class TestAIService(unittest.TestCase):
    """Test cases for the AIService class."""

    def setUp(self):
        """
        Sets up a board and AI service instance for testing.
        """
        self.board = Board(6, 7)
        self.ai_service = AIService(self.board)

    def test_get_valid_moves_empty_board(self):
        """
        Tests that all columns are valid on an empty board.
        """
        valid_moves = self.ai_service.get_valid_moves()
        self.assertEqual(len(valid_moves), 7)

    def test_get_valid_moves_full_column(self):
        """
        Tests that a full column is not included in valid moves.
        """
        # Fill column 3 completely
        for row in range(6):
            self.board.drop_piece(row, 3, 1)

        valid_moves = self.ai_service.get_valid_moves()
        self.assertNotIn(3, valid_moves)
        self.assertEqual(len(valid_moves), 6)

    def test_ai_takes_winning_move(self):
        """
        Tests that the AI takes a winning move when available.
        """
        # Set up a situation where AI (player 2) can win by placing in column 3
        self.board.drop_piece(0, 0, 2)
        self.board.drop_piece(0, 1, 2)
        self.board.drop_piece(0, 2, 2)
        # Column 3 should be the winning move

        best_move = self.ai_service.get_best_move(Difficulty.EASY)
        self.assertEqual(best_move, 3)

    def test_ai_blocks_opponent_win(self):
        """
        Tests that the AI blocks the opponent's winning move.
        """
        # Set up a situation where player 1 can win by placing in column 3
        self.board.drop_piece(0, 0, 1)
        self.board.drop_piece(0, 1, 1)
        self.board.drop_piece(0, 2, 1)
        # AI should block at column 3

        best_move = self.ai_service.get_best_move(Difficulty.MEDIUM)
        self.assertEqual(best_move, 3)

    def test_ai_prefers_center_column(self):
        """
        Tests that the AI prefers the center column on an empty board.
        """
        best_move = self.ai_service.get_best_move(Difficulty.MEDIUM)
        # Center column is 3 (0-indexed, middle of 7 columns)
        self.assertEqual(best_move, 3)

    def test_evaluate_window_four_in_a_row(self):
        """
        Tests that a window with 4 AI pieces scores highest.
        """
        window = [2, 2, 2, 2]
        score = self.ai_service.evaluate_window(window, 2)
        self.assertEqual(score, 100)

    def test_evaluate_window_three_with_empty(self):
        """
        Tests scoring for 3 pieces with 1 empty.
        """
        window = [2, 2, 2, 0]
        score = self.ai_service.evaluate_window(window, 2)
        self.assertEqual(score, 5)

    def test_evaluate_window_opponent_threat(self):
        """
        Tests that opponent's threats are penalized.
        """
        window = [1, 1, 1, 0]
        score = self.ai_service.evaluate_window(window, 2)
        self.assertEqual(score, -4)

    def test_is_terminal_node_win(self):
        """
        Tests detection of a winning terminal state.
        """
        # Create a horizontal win for player 2
        for col in range(4):
            self.board.drop_piece(0, col, 2)

        is_terminal, winner = self.ai_service.is_terminal_node()
        self.assertTrue(is_terminal)
        self.assertEqual(winner, 2)

    def test_is_terminal_node_not_terminal(self):
        """
        Tests that an ongoing game is not terminal.
        """
        self.board.drop_piece(0, 0, 1)
        self.board.drop_piece(0, 1, 2)

        is_terminal, winner = self.ai_service.is_terminal_node()
        self.assertFalse(is_terminal)
        self.assertIsNone(winner)

    def test_difficulty_easy_vs_hard(self):
        """
        Tests that different difficulty levels use different search depths.
        """
        # Easy difficulty should have depth 2
        self.assertEqual(Difficulty.EASY.value, 2)
        # Medium difficulty should have depth 4
        self.assertEqual(Difficulty.MEDIUM.value, 4)
        # Hard difficulty should have depth 6
        self.assertEqual(Difficulty.HARD.value, 6)

    def test_vertical_win_detection(self):
        """
        Tests that vertical wins are detected.
        """
        for row in range(4):
            self.board.drop_piece(row, 0, 2)

        is_terminal, winner = self.ai_service.is_terminal_node()
        self.assertTrue(is_terminal)
        self.assertEqual(winner, 2)

    def test_diagonal_win_detection(self):
        """
        Tests that diagonal wins are detected (positive slope).
        """
        self.board.drop_piece(0, 0, 2)
        self.board.drop_piece(1, 1, 2)
        self.board.drop_piece(2, 2, 2)
        self.board.drop_piece(3, 3, 2)

        is_terminal, winner = self.ai_service.is_terminal_node()
        self.assertTrue(is_terminal)
        self.assertEqual(winner, 2)

    def test_ai_move_in_complex_situation(self):
        """
        Tests AI decision in a more complex board state.
        """
        # Set up a more complex board
        self.board.drop_piece(0, 3, 1)  # Player in center
        self.board.drop_piece(0, 2, 2)  # AI
        self.board.drop_piece(1, 3, 1)  # Player stacking
        self.board.drop_piece(0, 4, 2)  # AI

        # AI should still make a valid move
        best_move = self.ai_service.get_best_move(Difficulty.MEDIUM)
        self.assertIn(best_move, self.ai_service.get_valid_moves())


if __name__ == '__main__':
    unittest.main()
