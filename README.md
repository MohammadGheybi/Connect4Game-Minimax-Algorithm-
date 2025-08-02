# Connect 4 Game with Minimax AI

A modular Connect 4 game implementation with Minimax AI algorithm and Alpha-Beta pruning, featuring both automated and interactive gameplay modes.

<p align="center">
  <img src="gameplay.gif" alt="Connect 4 Gameplay Demo" width="500"/>
</p>

## Features

- **Multiple Game Modes**:
  - AI vs CPU (automated)
  - User vs AI (interactive)
  - User vs CPU (interactive)

- **Configurable AI**:
  - Adjustable depth (1-6)
  - Optional Alpha-Beta pruning
  - Different difficulty levels

- **Interactive UI**:
  - Visual game board
  - Mouse-click controls
  - Real-time turn indicators
  - Settings display

## Installation

1. Install the required dependencies:
```bash
pip install -r requirements.txt
```

## Usage

Run the main game:
```bash
python main.py
```

### Main Menu Options

1. **Play Interactive Game**: Start a new game with custom settings
2. **Run Automated Testing**: Test AI performance with different configurations
3. **Run Automated Games**: Watch AI vs CPU games with UI
4. **Exit**: Quit the application

### Game Setup

When playing an interactive game, you can configure:

- **Game Mode**: Choose between AI vs CPU, User vs AI, or User vs CPU
- **AI Depth**: Set the Minimax search depth (1-6)
  - 1: Very Easy (Fast)
  - 2: Easy
  - 3: Medium
  - 4: Hard
  - 5: Very Hard
  - 6: Expert (Slow)
- **Alpha-Beta Pruning**: Enable/disable for faster computation

### How to Play

- **User vs AI/CPU**: Click on any column to drop your piece
- **AI vs CPU**: Watch the automated gameplay
- **Game ends** when someone gets 4 in a row or the board is full

## Technical Details

### Minimax Algorithm

The AI uses the Minimax algorithm with:
- Configurable search depth
- Alpha-Beta pruning optimization
- Position evaluation heuristics
- Terminal state detection

### CPU Algorithm

The CPU opponent uses a hybrid approach combining:
- **Heuristic-based scoring**: Evaluates board positions using the same scoring system as the AI
- **Greedy selection**: Chooses the move with the highest immediate score
- **Randomness factor**: 10% chance of making a random move to add unpredictability
- **No lookahead**: Makes decisions based only on the current board state (depth 0)

The CPU algorithm is designed to be:
- **Fast**: No recursive search, making it much quicker than the AI
- **Moderately challenging**: Uses position evaluation but without deep planning
- **Unpredictable**: Random moves prevent the CPU from being too predictable

### Game Logic

- 6x7 game board
- Win detection in all directions (horizontal, vertical, diagonal)
- Valid move validation
- Turn-based gameplay

## Performance Notes

- Higher depths (5-6) may take longer to compute moves
- Alpha-Beta pruning significantly improves performance
- Automated testing runs without UI for faster execution 