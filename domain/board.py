from typing import Optional

import numpy
import numpy.typing as npt


class Board:
    def __init__(self, row_count: int, col_count: int) -> None:
        """Initializes the board with the specified dimensions."""
        self.row_count = row_count
        self.col_count = col_count
        self.board_matrix: npt.NDArray[numpy.float64] = numpy.zeros((row_count, col_count))

    def board_is_full(self) -> bool:
        """Checks if the board is completely filled with no empty slots."""
        return not (self.board_matrix == 0).any()

    def drop_piece(self, row: int, column: int, piece: int) -> None:
        """Places a piece on the board at the specified row and column."""
        self.board_matrix[row][column] = piece

    def is_valid_location(self, col: int) -> bool:
        """Checks if the given column has at least one empty slot."""
        return self.board_matrix[self.row_count - 1][col] == 0

    def get_next_open_row(self, col: int) -> Optional[int]:
        """Finds the next available row in the given column."""
        for r in range(self.row_count):
            if self.board_matrix[r][col] == 0:
                return r
        return None
