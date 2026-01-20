import unittest
from domain.board import Board
from service.ai_service import AIService


class TestAIServiceWinCheck(unittest.TestCase):

    def setUp(self):
        """Sets up a board and AI service instance for testing."""
        self.board = Board(6, 7)
        self.ai_service = AIService(self.board)

    def test_winning_move_horizontal(self):
        """Tests the check_win method for a horizontal win condition."""
        for col in range(4):
            self.board.drop_piece(0, col, 1)
        self.assertTrue(self.ai_service.check_win(1))

    def test_winning_move_vertical(self):
        """Tests the check_win method for a vertical win condition."""
        for row in range(4):
            self.board.drop_piece(row, 0, 1)
        self.assertTrue(self.ai_service.check_win(1))

    def test_winning_move_diagonal_positive(self):
        """Tests the check_win method for a diagonal win (positive slope)."""
        self.board.drop_piece(0, 0, 2)
        self.board.drop_piece(1, 1, 2)
        self.board.drop_piece(2, 2, 2)
        self.board.drop_piece(3, 3, 2)
        self.assertTrue(self.ai_service.check_win(2))

    def test_winning_move_diagonal_negative(self):
        """Tests the check_win method for a diagonal win (negative slope)."""
        self.board.drop_piece(3, 0, 2)
        self.board.drop_piece(2, 1, 2)
        self.board.drop_piece(1, 2, 2)
        self.board.drop_piece(0, 3, 2)
        self.assertTrue(self.ai_service.check_win(2))


if __name__ == '__main__':
    unittest.main()
