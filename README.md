# Tic-Tac-Toe in Python (two players)

Console Tic-Tac-Toe written as a small exercise in object-oriented design: four classes, one job each, and input validation on every prompt.

![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?logo=python&logoColor=white)

## How it is built

| Class | Responsibility |
|---|---|
| `Player` | Holds a name and a symbol, validates both |
| `Menu` | Start screen and end screen, returns the choice |
| `Board` | The 3x3 grid: display, empty-cell check, update, reset |
| `Game` | Owns the players, the board and whose turn it is, and runs the loop |

The split matters: `Board` knows nothing about players and `Player` knows nothing about the grid, so the win check and the input validation can each be read without following the other.

**Validation.**
- Names: `name.isalpha()`, re-prompting until the input is letters only.
- Symbols: uppercased, then must be `X` or `O`. The second player is not forced into the remaining symbol, so both can pick `X` if they want; the code allows it.
- Moves: `is_cell_empty` checks whether the chosen cell still holds its original digit, so an occupied cell is rejected instead of overwritten.

**Board as a list of strings.** `["1".."9"]` is both the display and the state. `display_board` prints three rows joined by `|`, with a separator between them. Because the cells hold their own numbers until played, a player sees exactly which number to type.

**Game loop.** After each move the board is checked for a win across the eight lines (three rows, three columns, two diagonals) and for a full board, which is a draw. Win and draw both lead to the end menu, where you can restart (board resets, scores and names kept) or quit.

## Run it

```bash
git clone https://github.com/mostafa-3bdelaal/X-O_With_Py.git
cd "X-O_With_Py/X-O_With_Py"
python X_O_With_Py.py
```

No dependencies, standard library only.

## Limitations

- Two human players. There is no computer opponent, and therefore no minimax.
- No score tracking across rounds; restart clears the board and starts again.
- Text-only. A GUI version would need a different `Board` display but the same game logic.

## Author

Mostafa Ahmed, AI engineer.
