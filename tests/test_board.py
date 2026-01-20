import unittest
import numpy as np
from domain.board import Board

class TestBoard(unittest.TestCase):

    def setUp(self):
        """
        Sets up a board instance for testing.
        """
        self.board = Board(6, 7)  # A common Connect Four board size (6 rows, 7 columns).

    def test_board_initialization(self):
        """
        Tests that the board is initialized with zeros and the correct dimensions.
        """
        self.assertEqual(self.board.row_count, 6)
        self.assertEqual(self.board.col_count, 7)
        self.assertTrue(np.array_equal(self.board.board_matrix, np.zeros((6, 7))))

    def test_board_is_full(self):
        """
        Tests the board_is_full method for an empty board and a full board.
        """
        self.assertFalse(self.board.board_is_full())  # Empty board is not full.

        # Fill the board completely.
        self.board.board_matrix = np.ones((6, 7))
        self.assertTrue(self.board.board_is_full())  # Full board should return True.

    def test_drop_piece(self):
        """
        Tests the drop_piece method to ensure a piece is placed correctly.
        """
        self.board.drop_piece(0, 0, 1)  # Place a piece in the top-left corner.
        self.assertEqual(self.board.board_matrix[0, 0], 1)

    def test_is_valid_location(self):
        """
        Tests the is_valid_location method for a valid and invalid column.
        """
        self.assertTrue(self.board.is_valid_location(0))  # Empty column should be valid.

        # Fill a column completely.
        self.board.board_matrix[:, 0] = 1
        self.assertFalse(self.board.is_valid_location(0))  # Full column should be invalid.

if __name__ == '__main__':
    unittest.main()
