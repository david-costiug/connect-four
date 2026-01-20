import sys

from domain.board import Board
from service.ai_service import AIService

# Board dimensions
ROWS = 6
COLS = 7


def main():
    """Main entry point for the Connect Four game."""
    board = Board(ROWS, COLS)
    ai_service = AIService(board)

    if "--console" in sys.argv:
        from ui.console_ui import ConsoleUi
        ui = ConsoleUi(board, ai_service)
    else:
        from ui.gui import GUI
        ui = GUI(board, ai_service)

    ui.start()


if __name__ == "__main__":
    main()
