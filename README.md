# Connect Four

A Connect Four game with AI opponent using Minimax algorithm with alpha-beta pruning.

## Features

- GUI mode (Pygame)
- Console mode
- Three difficulty levels (Easy, Medium, Hard)
- AI using Minimax with alpha-beta pruning for optimal move selection

## Installation

```bash
pip install -r requirements.txt
```

## Usage

```bash
# GUI mode (default)
python app_start.py

# Console mode
python app_start.py --console
```

## How to Play

1. Select a difficulty level (Easy, Medium, or Hard)
2. Click on a column to drop your piece (red)
3. The AI will automatically make its move (yellow)
4. Connect four pieces in a row (horizontally, vertically, or diagonally) to win!

## Difficulty Levels

- **Easy**: AI looks 2 moves ahead
- **Medium**: AI looks 4 moves ahead
- **Hard**: AI looks 6 moves ahead


## Running Tests

```bash
python -m unittest discover tests -v
```

## Requirements

- Python 3.8+
- Pygame >= 2.0.0
- NumPy >= 1.20.0
