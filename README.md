# Tetris

A classic Tetris implementation built with Python, featuring all seven standard tetrominoes, score tracking, and smooth gameplay mechanics.

## 🎮 Features

### Classic Tetris Gameplay
- All 7 standard tetromino pieces (I, J, L, O, S, T, Z)
- Piece rotation with center-point pivoting
- Smooth piece movement and controls
- Hard drop functionality for instant placement
- Automatic line clearing with score calculation

### Scoring System
- **Score Formula**: Points = (Rows Cleared)²
- Clear multiple rows simultaneously for exponential score growth
- Real-time score display during gameplay

### Game Mechanics
- Pieces spawn at the top center of the board
- Automatic downward movement with timer
- Game over detection when pieces can't spawn
- Instant restart capability

## 🚀 Getting Started

### Prerequisites
- Python 3.x

### Required Files
Ensure these files are in the same directory:
- `tetris.py` (or your main file name)
- `cmu_112_graphics.py` (graphics framework)

### Running the Game
```bash
python tetris.py
```

## 🎯 How to Play

### Controls
| Key | Action |
|-----|--------|
| `←` Left Arrow | Move piece left |
| `→` Right Arrow | Move piece right |
| `↓` Down Arrow | Soft drop (move down faster) |
| `↑` Up Arrow | Rotate piece clockwise |
| `Space` | Hard drop (instant placement) |
| `R` | Restart game |

### Objective
- Clear horizontal lines by filling them completely with pieces
- Prevent pieces from stacking to the top of the board
- Score as many points as possible by clearing multiple lines at once

### Scoring Strategy
- **1 row**: 1 point (1²)
- **2 rows**: 4 points (2²)
- **3 rows**: 9 points (3²)
- **4 rows (Tetris)**: 16 points (4²)

*Clearing multiple rows simultaneously yields exponentially more points!*

## 🎨 Tetromino Pieces

The game includes all seven standard tetromino shapes:

```
I-Piece (Red)        J-Piece (Yellow)     L-Piece (Magenta)
████                 █                       █
                     ███                   ███

O-Piece (Pink)       S-Piece (Cyan)       T-Piece (Green)
██                     ██                   █
██                   ██                    ███

Z-Piece (Orange)
██
 ██
```

## 🛠️ Technical Implementation

### Board Structure
- **Grid Size**: 25 rows × 10 columns
- **Cell Size**: 20 pixels
- **Board Representation**: 2D list tracking cell colors
- **Empty Cells**: Marked with "blue" color

### Collision Detection
The `fallingPieceIsLegal()` function checks:
- ✅ Piece stays within board boundaries
- ✅ No overlap with placed pieces
- ✅ Valid position after rotation

### Rotation Algorithm
- Uses matrix transposition for 90° clockwise rotation
- Adjusts piece position to maintain center-point rotation
- Validates rotation legality before applying
- Reverts to previous state if rotation is blocked

```python
# Rotation Matrix Transform
for row in range(oldRows):
    for col in range(oldCols-1, -1, -1):
        result[i][j] = oldPiece[row][col]
```

### Line Clearing Logic
```python
removeFullRows():
  1. Scan board for completely filled rows
  2. Remove all full rows
  3. Add empty rows to top
  4. Calculate score: (rows cleared)²
```

## 📊 Game Configuration

### Customizable Parameters
Located in `gameDimensions()`:
```python
rows = 25        # Board height
cols = 10        # Board width
cellSize = 20    # Pixel size of each cell
margin = 25      # Border margin
```

### Timer Settings
```python
app.timerDelay = 300  # Milliseconds between automatic drops
```

## 🧩 Code Structure

```
tetris.py
├── Game Setup
│   ├── gameDimensions()     - Board configuration
│   ├── appStarted()         - Initialize game state
│   └── boardPieces()        - Define tetromino shapes
│
├── Piece Control
│   ├── newFallingPiece()    - Spawn random piece
│   ├── moveFallingPiece()   - Handle movement
│   ├── rotateFallingPiece() - Rotate with validation
│   └── placeFallingPiece()  - Lock piece to board
│
├── Game Logic
│   ├── fallingPieceIsLegal() - Collision detection
│   ├── removeFullRows()      - Line clearing & scoring
│   └── timerFired()          - Automatic piece drop
│
└── Rendering
    ├── drawBoard()           - Render placed pieces
    ├── drawFallingPiece()    - Render active piece
    ├── drawGameOver()        - Game over screen
    └── redrawAll()           - Master draw function
```

## 🎯 Game Flow

```
Start Game
    ↓
Spawn Random Piece (top-center)
    ↓
[Game Loop]
    ├─→ User Input (move/rotate)
    ├─→ Automatic Drop (timer)
    ├─→ Collision Check
    ├─→ Place Piece (if at bottom)
    ├─→ Clear Full Rows
    ├─→ Update Score
    └─→ Check Game Over
         ↓
    New Piece or End Game
```

## 🚀 Future Enhancements

Potential improvements:
- **Levels & Speed**: Increase fall speed as score grows
- **Next Piece Preview**: Show upcoming piece
- **Hold Piece**: Store piece for later use
- **Ghost Piece**: Show where piece will land
- **Sound Effects**: Audio for movements and line clears
- **High Score**: Persistent score tracking
- **Combo System**: Bonus points for consecutive clears
- **Wall Kicks**: Advanced rotation adjustments
- **Leaderboard**: Local or online score comparison
- **Different Modes**: Marathon, Sprint, Ultra

## 📈 Advanced Strategies

### Tetris Setup (4-Line Clear)
- Leave one column open on the side
- Build flat layers 4 rows high
- Use I-piece to clear all 4 rows simultaneously (16 points!)

### T-Spin Technique
- Rotate T-piece into tight spaces
- Can clear difficult gaps efficiently

### Downstacking
- Always maintain a relatively flat surface
- Avoid creating unreachable holes

## 🐛 Known Limitations

- No wall kick implementation (rotation may be blocked near walls)
- No hold piece functionality
- Fixed difficulty (no progressive speed increase)
- No multiplayer support

## 📝 Credits

**Author**: Sebastian Andreu (sandreu)  
**Course**: CMU 15-112  
**Framework**: CMU 112 Graphics Library

## 📄 License

This project was created for educational purposes as part of CMU's 15-112 course.

---

*Classic gameplay, endless fun! Press 'R' to restart and beat your high score!* 🎮